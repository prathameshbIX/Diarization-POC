from typing import List
from app.models.schemas import DiarizationResponse, DiarizationResult, EngineInfo
from app.engines.base import BaseDiarizationEngine
from app.engines.pyannote_engine import PyAnnoteEngine
from app.engines.whisper_engine import WhisperEngine
from app.engines.assemblyai_engine import AssemblyAIEngine
from app.engines.gladia_engine import GladiaEngine


class DiarizationService:
    def __init__(self):
        self._engines: dict[str, BaseDiarizationEngine] = {
            "pyannote": PyAnnoteEngine(),
            "whisper": WhisperEngine(),
            "assemblyai": AssemblyAIEngine(),
            "gladia": GladiaEngine(),
        }

    def get_available_engines(self) -> List[EngineInfo]:
        return [
            EngineInfo(
                id=engine_id,
                name=engine.name,
                description=engine.description,
                available=engine.is_available,
            )
            for engine_id, engine in self._engines.items()
        ]

    async def process(
        self,
        audio_data: bytes,
        filename: str,
        engine: str,
    ) -> DiarizationResponse:
        selected_engine = self._engines.get(engine)
        if not selected_engine:
            selected_engine = self._engines["pyannote"]
            engine = "pyannote"

        result: DiarizationResult = await selected_engine.diarize(audio_data, filename)

        return DiarizationResponse(
            success=True,
            engine=engine,
            filename=filename,
            result=result,
        )

