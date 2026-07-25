from pydantic import BaseModel


class ResumeUploadResponse(BaseModel):
    filename: str
    original_filename: str
    size: int
    message: str