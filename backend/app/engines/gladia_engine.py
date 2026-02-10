import tempfile
import asyncio
import httpx
import time
from pathlib import Path

from app.engines.base import BaseDiarizationEngine
from app.models.schemas import DiarizationResult, Speaker, Segment
from app.config import get_settings

SPEAKER_COLORS = [
    "#6366f1",
    "#ec4899",
    "#14b8a6",
    "#f59e0b",
    "#8b5cf6",
    "#22c55e",
    "#ef4444",
    "#3b82f6",
    "#f97316",
    "#06b6d4",
]

GLADIA_API_BASE = "https://api.gladia.io/v2"


class GladiaEngine(BaseDiarizationEngine):
    @property
    def name(self) -> str:
        return "Gladia"

    @property
    def description(self) -> str:
        return "Cloud-based diarization using Gladia API"

    @property
    def is_available(self) -> bool:
        settings = get_settings()
        return bool(settings.gladia_api_key)

    async def diarize(self, audio_data: bytes, filename: str) -> DiarizationResult:
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self._process_audio, audio_data, filename)

    def _process_audio(self, audio_data: bytes, filename: str) -> DiarizationResult:
        settings = get_settings()
        api_key = settings.gladia_api_key

        headers = {
            "x-gladia-key": api_key,
        }

        suffix = Path(filename).suffix or ".wav"
        content_type = self._get_content_type(suffix)

        with httpx.Client(timeout=300.0) as client:
            upload_response = client.post(
                f"{GLADIA_API_BASE}/upload",
                headers=headers,
                files={"audio": (filename, audio_data, content_type)},
            )
            upload_response.raise_for_status()
            audio_url = upload_response.json()["audio_url"]

            transcription_response = client.post(
                f"{GLADIA_API_BASE}/transcription",
                headers={**headers, "Content-Type": "application/json"},
                json={
                    "audio_url": audio_url,
                    "diarization": True,
                },
            )
            transcription_response.raise_for_status()
            result_url = transcription_response.json()["result_url"]

            while True:
                result_response = client.get(result_url, headers=headers)
                result_response.raise_for_status()
                result_data = result_response.json()

                if result_data["status"] == "done":
                    break
                elif result_data["status"] == "error":
                    raise Exception(f"Gladia transcription failed: {result_data.get('error', 'Unknown error')}")

                time.sleep(1)

        return self._parse_result(result_data)

    def _get_content_type(self, suffix: str) -> str:
        content_types = {
            ".wav": "audio/wav",
            ".mp3": "audio/mpeg",
            ".m4a": "audio/mp4",
            ".flac": "audio/flac",
            ".ogg": "audio/ogg",
            ".webm": "audio/webm",
        }
        return content_types.get(suffix.lower(), "audio/wav")

    def _parse_result(self, result_data: dict) -> DiarizationResult:
        speaker_map: dict[str, int] = {}
        speakers: list[Speaker] = []
        segments: list[Segment] = []
        total_duration = 0.0

        transcription = result_data.get("result", {}).get("transcription", {})
        utterances = transcription.get("utterances", [])

        for utterance in utterances:
            speaker_label = str(utterance.get("speaker", 0))

            if speaker_label not in speaker_map:
                speaker_idx = len(speaker_map)
                speaker_map[speaker_label] = speaker_idx
                speakers.append(
                    Speaker(
                        id=f"speaker_{speaker_idx}",
                        label=f"Speaker {speaker_idx + 1}",
                        color=SPEAKER_COLORS[speaker_idx % len(SPEAKER_COLORS)],
                    )
                )

            speaker_idx = speaker_map[speaker_label]
            start_time = utterance.get("start", 0.0)
            end_time = utterance.get("end", 0.0)

            segments.append(
                Segment(
                    speaker_id=f"speaker_{speaker_idx}",
                    speaker_label=f"Speaker {speaker_idx + 1}",
                    start_time=start_time,
                    end_time=end_time,
                    text=utterance.get("text", ""),
                )
            )

            if end_time > total_duration:
                total_duration = end_time

        return DiarizationResult(
            speakers=speakers,
            segments=segments,
            total_duration=total_duration,
        )

