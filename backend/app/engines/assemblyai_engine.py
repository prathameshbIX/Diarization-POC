import tempfile
import asyncio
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


class AssemblyAIEngine(BaseDiarizationEngine):
    @property
    def name(self) -> str:
        return "AssemblyAI"

    @property
    def description(self) -> str:
        return "Cloud-based diarization using AssemblyAI API"

    @property
    def is_available(self) -> bool:
        settings = get_settings()
        return bool(settings.assemblyai_api_key)

    async def diarize(self, audio_data: bytes, filename: str) -> DiarizationResult:
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self._process_audio, audio_data, filename)

    def _process_audio(self, audio_data: bytes, filename: str) -> DiarizationResult:
        import assemblyai as aai

        settings = get_settings()
        aai.settings.api_key = settings.assemblyai_api_key

        suffix = Path(filename).suffix or ".wav"
        with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp_file:
            tmp_file.write(audio_data)
            tmp_path = tmp_file.name

        try:
            config = aai.TranscriptionConfig(
                speaker_labels=True,
                speech_models=["universal-2"],
            )
            transcriber = aai.Transcriber()
            transcript = transcriber.transcribe(tmp_path, config=config)

            if transcript.status == aai.TranscriptStatus.error:
                raise Exception(f"AssemblyAI transcription failed: {transcript.error}")

            speaker_map: dict[str, int] = {}
            speakers: list[Speaker] = []
            segments: list[Segment] = []
            total_duration = 0.0

            if transcript.utterances:
                for utterance in transcript.utterances:
                    speaker_label = utterance.speaker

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
                    start_time = utterance.start / 1000.0
                    end_time = utterance.end / 1000.0

                    segments.append(
                        Segment(
                            speaker_id=f"speaker_{speaker_idx}",
                            speaker_label=f"Speaker {speaker_idx + 1}",
                            start_time=start_time,
                            end_time=end_time,
                            text=utterance.text or "",
                        )
                    )

                    if end_time > total_duration:
                        total_duration = end_time

            return DiarizationResult(
                speakers=speakers,
                segments=segments,
                total_duration=total_duration,
            )
        finally:
            Path(tmp_path).unlink(missing_ok=True)
