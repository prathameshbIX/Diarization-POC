from abc import ABC, abstractmethod
from app.models.schemas import DiarizationResult


class BaseDiarizationEngine(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        pass

    @property
    def is_available(self) -> bool:
        return True

    @abstractmethod
    async def diarize(self, audio_data: bytes, filename: str) -> DiarizationResult:
        pass

