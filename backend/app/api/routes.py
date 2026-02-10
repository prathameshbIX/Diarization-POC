from fastapi import APIRouter, File, UploadFile, Form
from app.services.diarization_service import DiarizationService
from app.models.schemas import DiarizationResponse, AvailableEnginesResponse

router = APIRouter()
diarization_service = DiarizationService()


@router.get("/engines", response_model=AvailableEnginesResponse)
async def get_available_engines():
    engines = diarization_service.get_available_engines()
    return AvailableEnginesResponse(engines=engines)


@router.post("/diarize", response_model=DiarizationResponse)
async def diarize_audio(
    file: UploadFile = File(...),
    engine: str = Form(default="pyannote"),
):
    audio_data = await file.read()
    result = await diarization_service.process(
        audio_data=audio_data,
        filename=file.filename,
        engine=engine,
    )
    return result

