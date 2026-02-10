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


class PyAnnoteEngine(BaseDiarizationEngine):
    def __init__(self):
        self._pipeline = None

    @property
    def name(self) -> str:
        return "PyAnnote"

    @property
    def description(self) -> str:
        return "State-of-the-art speaker diarization using PyAnnote Audio"

    @property
    def is_available(self) -> bool:
        settings = get_settings()
        return bool(settings.huggingface_token)

    def _get_pipeline(self):
        if self._pipeline is None:
            from pyannote.audio import Pipeline
            import torch

            settings = get_settings()
            self._pipeline = Pipeline.from_pretrained(
                "pyannote/speaker-diarization-3.1",
                token=settings.huggingface_token,
            )
            if torch.cuda.is_available():
                self._pipeline.to(torch.device("cuda"))
        return self._pipeline

    def _convert_to_wav(self, audio_data: bytes, original_suffix: str) -> str:
        import soundfile as sf
        import torchaudio
        import torch
        import io

        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as wav_file:
            wav_path = wav_file.name

        with tempfile.NamedTemporaryFile(suffix=original_suffix, delete=False) as tmp_file:
            tmp_file.write(audio_data)
            tmp_path = tmp_file.name

        try:
            waveform, sample_rate = torchaudio.load(tmp_path)
            if waveform.shape[0] > 1:
                waveform = torch.mean(waveform, dim=0, keepdim=True)
            torchaudio.save(wav_path, waveform, sample_rate)
        except Exception:
            with open(wav_path, "wb") as f:
                f.write(audio_data)
        finally:
            Path(tmp_path).unlink(missing_ok=True)

        return wav_path

    async def diarize(self, audio_data: bytes, filename: str) -> DiarizationResult:
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, self._process_audio, audio_data, filename)

    def _process_audio(self, audio_data: bytes, filename: str) -> DiarizationResult:
        suffix = Path(filename).suffix or ".wav"
        wav_path = self._convert_to_wav(audio_data, suffix)

        try:
            pipeline = self._get_pipeline()
            diarization = pipeline(wav_path)

            speaker_map: dict[str, int] = {}
            speakers: list[Speaker] = []
            segments: list[Segment] = []
            total_duration = 0.0

            for turn, _, speaker_label in diarization.itertracks(yield_label=True):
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
                segments.append(
                    Segment(
                        speaker_id=f"speaker_{speaker_idx}",
                        speaker_label=f"Speaker {speaker_idx + 1}",
                        start_time=turn.start,
                        end_time=turn.end,
                        text="",
                    )
                )

                if turn.end > total_duration:
                    total_duration = turn.end

            return DiarizationResult(
                speakers=speakers,
                segments=segments,
                total_duration=total_duration,
            )
        finally:
            Path(wav_path).unlink(missing_ok=True)
