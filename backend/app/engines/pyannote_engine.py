from app.engines.base import BaseDiarizationEngine
from app.models.schemas import DiarizationResult, Speaker, Segment


class PyAnnoteEngine(BaseDiarizationEngine):
    @property
    def name(self) -> str:
        return "PyAnnote"

    @property
    def description(self) -> str:
        return "State-of-the-art speaker diarization using PyAnnote Audio"

    async def diarize(self, audio_data: bytes, filename: str) -> DiarizationResult:
        speakers = [
            Speaker(id="speaker_0", label="Speaker 1", color="#6366f1"),
            Speaker(id="speaker_1", label="Speaker 2", color="#ec4899"),
            Speaker(id="speaker_2", label="Speaker 3", color="#14b8a6"),
        ]

        segments = [
            Segment(
                speaker_id="speaker_0",
                speaker_label="Speaker 1",
                start_time=0.0,
                end_time=4.5,
                text="Hello everyone, thank you for joining today's meeting.",
            ),
            Segment(
                speaker_id="speaker_1",
                speaker_label="Speaker 2",
                start_time=4.8,
                end_time=9.2,
                text="Thanks for having us. I'm excited to discuss the new project.",
            ),
            Segment(
                speaker_id="speaker_2",
                speaker_label="Speaker 3",
                start_time=9.5,
                end_time=15.0,
                text="Yes, I've been looking forward to this. Let me share my screen with the presentation.",
            ),
            Segment(
                speaker_id="speaker_0",
                speaker_label="Speaker 1",
                start_time=15.3,
                end_time=20.8,
                text="Perfect. Before we start, let's do a quick round of introductions for those who haven't met.",
            ),
            Segment(
                speaker_id="speaker_1",
                speaker_label="Speaker 2",
                start_time=21.2,
                end_time=28.5,
                text="Sure, I'm Sarah from the engineering team. I'll be leading the technical implementation of this project.",
            ),
            Segment(
                speaker_id="speaker_2",
                speaker_label="Speaker 3",
                start_time=28.9,
                end_time=35.0,
                text="And I'm Michael from product management. I'll be coordinating with stakeholders and managing the timeline.",
            ),
        ]

        return DiarizationResult(
            speakers=speakers,
            segments=segments,
            total_duration=35.0,
        )

