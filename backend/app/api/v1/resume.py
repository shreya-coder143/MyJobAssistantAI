from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.resume import ResumeUploadResponse
from app.services.resume_service import save_resume
from app.utils.file_utils import validate_file

router = APIRouter(
    prefix="/resume",
    tags=["Resume"],
)


@router.post("/upload", response_model=ResumeUploadResponse)
async def upload_resume(file: UploadFile = File(...)):
    if not validate_file(file.filename):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed.",
        )

    result = await save_resume(file)

    return {
        **result,
        "message": "Resume uploaded successfully.",
    }