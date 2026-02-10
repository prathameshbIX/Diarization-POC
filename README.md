# Diarization POC

A proof-of-concept application for experimenting with different speaker diarization libraries and APIs.

## Project Structure

```
├── backend/                    # Python FastAPI backend
│   ├── app/
│   │   ├── api/               # API routes
│   │   ├── engines/           # Diarization engine implementations
│   │   │   ├── base.py        # Base engine interface
│   │   │   ├── pyannote_engine.py
│   │   │   ├── whisper_engine.py
│   │   │   └── assemblyai_engine.py
│   │   ├── models/            # Pydantic schemas
│   │   ├── services/          # Business logic
│   │   └── main.py            # FastAPI application
│   └── pyproject.toml
│
└── frontend/                   # React TypeScript frontend
    ├── src/
    │   ├── api/               # API client
    │   ├── components/        # React components
    │   ├── types/             # TypeScript types
    │   └── App.tsx
    └── package.json
```

## Prerequisites

- Python 3.10+
- Node.js 18+
- uv (Python package manager)

## Getting Started

### Backend Setup

```bash
cd backend
uv sync
uv run uvicorn app.main:app --reload --port 8000
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at http://localhost:5173

## Adding New Diarization Engines

1. Create a new file in `backend/app/engines/` (e.g., `my_engine.py`)
2. Implement the `BaseDiarizationEngine` interface:

```python
from app.engines.base import BaseDiarizationEngine
from app.models.schemas import DiarizationResult, Speaker, Segment

class MyEngine(BaseDiarizationEngine):
    @property
    def name(self) -> str:
        return "My Engine"

    @property
    def description(self) -> str:
        return "Description of my engine"

    async def diarize(self, audio_data: bytes, filename: str) -> DiarizationResult:
        # Implement diarization logic
        pass
```

3. Register the engine in `backend/app/services/diarization_service.py`:

```python
from app.engines.my_engine import MyEngine

class DiarizationService:
    def __init__(self):
        self._engines = {
            # ... existing engines
            "my_engine": MyEngine(),
        }
```

## API Endpoints

- `GET /api/engines` - List available diarization engines
- `POST /api/diarize` - Process audio file with selected engine
- `GET /health` - Health check endpoint

## Current Status

All engines currently return **mock data** for POC purposes. Real implementations can be added by modifying the respective engine files.

