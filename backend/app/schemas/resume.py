from typing import List

from pydantic import BaseModel


class ResumeAnalysis(BaseModel):
    matched_role: str
    summary: str
    recommendations: List[str]
    confidence: int


class ResumeUploadResponse(BaseModel):
    filename: str
    original_filename: str
    size: int
    message: str
    analysis: ResumeAnalysis