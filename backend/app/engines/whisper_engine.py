from app.engines.base import BaseDiarizationEngine
from app.models.schemas import DiarizationResult, Speaker, Segment


class WhisperEngine(BaseDiarizationEngine):
    @property
    def name(self) -> str:
        return "Whisper + Diarization"

    @property
    def description(self) -> str:
        return "OpenAI Whisper with speaker diarization pipeline"

    async def diarize(self, audio_data: bytes, filename: str) -> DiarizationResult:
        speakers = [
            Speaker(id="speaker_0", label="Alex", color="#f59e0b"),
            Speaker(id="speaker_1", label="Jordan", color="#8b5cf6"),
        ]

        segments = [
            Segment(
                speaker_id="speaker_0",
                speaker_label="Alex",
                start_time=0.0,
                end_time=6.2,
                text="Welcome to the podcast! Today we're discussing the future of artificial intelligence.",
            ),
            Segment(
                speaker_id="speaker_1",
                speaker_label="Jordan",
                start_time=6.5,
                end_time=14.0,
                text="Thanks for having me, Alex. AI has been evolving rapidly, and I think we're at a pivotal moment in its development.",
            ),
            Segment(
                speaker_id="speaker_0",
                speaker_label="Alex",
                start_time=14.3,
                end_time=22.8,
                text="Absolutely. What do you think are the most significant breakthroughs we've seen in the past year?",
            ),
            Segment(
                speaker_id="speaker_1",
                speaker_label="Jordan",
                start_time=23.1,
                end_time=32.5,
                text="I'd say the advancement in large language models and their ability to understand context has been remarkable. We're seeing applications we couldn't have imagined before.",
            ),
            Segment(
                speaker_id="speaker_0",
                speaker_label="Alex",
                start_time=32.8,
                end_time=40.0,
                text="That's a great point. Let's dive deeper into some specific use cases our listeners might find interesting.",
            ),
        ]

        return DiarizationResult(
            speakers=speakers,
            segments=segments,
            total_duration=40.0,
        )

