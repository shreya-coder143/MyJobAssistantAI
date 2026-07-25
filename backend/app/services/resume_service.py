from pathlib import Path
from fastapi import UploadFile

from app.utils.file_utils import generate_filename

UPLOAD_DIR = Path("uploads/resumes")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


async def save_resume(file: UploadFile):
    filename = generate_filename(file.filename)
    filepath = UPLOAD_DIR / filename

    content = await file.read()
    filepath.write_bytes(content)

    return {
        "filename": filename,
        "original_filename": file.filename,
        "size": len(content),
    }