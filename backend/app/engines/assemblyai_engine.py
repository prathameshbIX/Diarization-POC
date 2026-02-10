from app.engines.base import BaseDiarizationEngine
from app.models.schemas import DiarizationResult, Speaker, Segment


class AssemblyAIEngine(BaseDiarizationEngine):
    @property
    def name(self) -> str:
        return "AssemblyAI"

    @property
    def description(self) -> str:
        return "Cloud-based diarization using AssemblyAI API"

    async def diarize(self, audio_data: bytes, filename: str) -> DiarizationResult:
        speakers = [
            Speaker(id="speaker_A", label="Customer", color="#ef4444"),
            Speaker(id="speaker_B", label="Support Agent", color="#22c55e"),
        ]

        segments = [
            Segment(
                speaker_id="speaker_B",
                speaker_label="Support Agent",
                start_time=0.0,
                end_time=5.5,
                text="Thank you for calling customer support. My name is Lisa. How can I help you today?",
            ),
            Segment(
                speaker_id="speaker_A",
                speaker_label="Customer",
                start_time=5.8,
                end_time=12.0,
                text="Hi Lisa, I'm having trouble with my recent order. It shows as delivered but I haven't received it.",
            ),
            Segment(
                speaker_id="speaker_B",
                speaker_label="Support Agent",
                start_time=12.3,
                end_time=18.5,
                text="I'm sorry to hear that. Let me look into this for you. Could you please provide your order number?",
            ),
            Segment(
                speaker_id="speaker_A",
                speaker_label="Customer",
                start_time=18.8,
                end_time=22.0,
                text="Sure, it's ORDER-2024-78543.",
            ),
            Segment(
                speaker_id="speaker_B",
                speaker_label="Support Agent",
                start_time=22.3,
                end_time=30.0,
                text="Thank you. I can see the order here. Let me check the delivery status and tracking information for you.",
            ),
            Segment(
                speaker_id="speaker_A",
                speaker_label="Customer",
                start_time=30.3,
                end_time=33.5,
                text="I appreciate your help with this.",
            ),
            Segment(
                speaker_id="speaker_B",
                speaker_label="Support Agent",
                start_time=33.8,
                end_time=42.0,
                text="Of course! I found the issue. It appears the package was delivered to a neighbor. I'll arrange for a redelivery right away.",
            ),
        ]

        return DiarizationResult(
            speakers=speakers,
            segments=segments,
            total_duration=42.0,
        )

