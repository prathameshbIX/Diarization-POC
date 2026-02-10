from pydantic import BaseModel
from typing import List


class Speaker(BaseModel):
    id: str
    label: str
    color: str


class Segment(BaseModel):
    speaker_id: str
    speaker_label: str
    start_time: float
    end_time: float
    text: str


class DiarizationResult(BaseModel):
    speakers: List[Speaker]
    segments: List[Segment]
    total_duration: float


class DiarizationResponse(BaseModel):
    success: bool
    engine: str
    filename: str
    result: DiarizationResult


class EngineInfo(BaseModel):
    id: str
    name: str
    description: str
    available: bool


class AvailableEnginesResponse(BaseModel):
    engines: List[EngineInfo]

