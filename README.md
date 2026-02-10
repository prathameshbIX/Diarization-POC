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
    │   │   │   ├── assemblyai_engine.py
    │   │   │   └── gladia_engine.py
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
- HuggingFace account with accepted PyAnnote model license

## Getting Started

### Backend Setup

1. Create a `.env` file in the `backend/` directory:

```bash
cd backend
cp env.example .env
```

2. Add your tokens to `.env`:

```
HUGGINGFACE_TOKEN=your_huggingface_token_here
ASSEMBLYAI_API_KEY=your_assemblyai_api_key_here
GLADIA_API_KEY=your_gladia_api_key_here
```

To get a HuggingFace token:
- Create an account at https://huggingface.co
- Accept the license at https://huggingface.co/pyannote/speaker-diarization-3.1
- Accept the license at https://huggingface.co/pyannote/segmentation-3.0
- Generate a token at https://huggingface.co/settings/tokens

To get an AssemblyAI API key:
- Create an account at https://www.assemblyai.com
- Get your API key from https://www.assemblyai.com/app/account

To get a Gladia API key:
- Create an account at https://www.gladia.io
- Get your API key from https://app.gladia.io/account

3. Create and activate a virtual environment:

```bash
uv venv
```

On Windows:
```bash
.venv\Scripts\activate
```

On macOS/Linux:
```bash
source .venv/bin/activate
```

4. Install dependencies and run:

```bash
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

## Implemented Engines

| Engine | Status | Description |
|--------|--------|-------------|
| PyAnnote | ✅ Implemented | State-of-the-art speaker diarization using PyAnnote Audio 3.1 |
| Whisper | 🔲 Mock | OpenAI Whisper with speaker diarization (returns mock data) |
| AssemblyAI | ✅ Implemented | Cloud-based diarization using AssemblyAI API |
| Gladia | ✅ Implemented | Cloud-based diarization using Gladia API |

## Notes

- PyAnnote requires a HuggingFace token and accepted model licenses
- First run will download the PyAnnote model (~1GB)
- GPU acceleration is automatically used if available (CUDA)
- AssemblyAI requires an API key from https://www.assemblyai.com
- Gladia requires an API key from https://www.gladia.io

