from pathlib import Path
import uuid

ALLOWED_EXTENSIONS = {".pdf", ".docx"}


def validate_file(filename: str) -> bool:
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS


def generate_filename(filename: str) -> str:
    extension = Path(filename).suffix.lower()
    return f"{uuid.uuid4()}{extension}"