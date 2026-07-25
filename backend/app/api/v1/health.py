from pathlib import Path

from fastapi import APIRouter
from fastapi.responses import FileResponse, JSONResponse

router = APIRouter(tags=["Health"])

FRONTEND_INDEX = Path(__file__).resolve().parents[4] / "frontend" / "index.html"


@router.get("/", include_in_schema=False)
async def root():
    return FileResponse(FRONTEND_INDEX, media_type="text/html")


@router.get("/health", include_in_schema=False)
async def health():
    return JSONResponse(
        {
            "application": "MyJobAssistant",
            "status": "Healthy",
            "service": "backend-api",
        }
    )