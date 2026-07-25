import os
import re
from pathlib import Path
from typing import Dict, List

import google.generativeai as genai

from app.core.config import settings


DOCUMENTS = {
    "Python Developer": [
        "Python development with FastAPI and backend APIs",
        "Experience building server-side applications and database integrations",
        "Familiarity with REST APIs, SQL, and scalable web services",
    ],
    "Data Scientist": [
        "Machine learning, statistics, and data analysis workflows",
        "Experience with Python, pandas, numpy, and analytical modeling",
        "Strong background in deriving insights from structured and unstructured data",
    ],
    "Frontend Developer": [
        "Modern frontend development with React and TypeScript",
        "Experience building responsive UI components and user interfaces",
        "Knowledge of JavaScript, CSS, and client-side application architecture",
    ],
    "DevOps Engineer": [
        "Deployment automation, infrastructure, and cloud operations",
        "Experience with Docker, CI/CD, Linux, and production environments",
        "Strong focus on reliability, monitoring, and continuous delivery",
    ],
    "Product Manager": [
        "Product strategy, roadmap planning, and stakeholder communication",
        "Experience prioritizing features and aligning teams around business goals",
        "Comfort working across engineering, design, and go-to-market functions",
    ],
}


def _normalize_text(text: str) -> str:
    """Normalize whitespace and lowercase text for consistent matching."""
    return re.sub(r"\s+", " ", text.lower()).strip()


def _tokenize(text: str) -> List[str]:
    """Split text into lowercase tokens for lightweight retrieval scoring."""
    return [token for token in re.findall(r"[a-zA-Z0-9]+", text.lower()) if token]


def _score_document(query_tokens: List[str], document_text: str) -> int:
    """Count shared tokens between the query and a document chunk."""
    document_tokens = set(_tokenize(document_text))
    query_set = set(query_tokens)
    return len(query_set & document_tokens)


def _build_gemini_prompt(text: str) -> str:
    """Create a concise prompt for Gemini analysis of a resume."""
    return (
        "You are an expert career assistant. Analyze this resume text and return a JSON object with: "
        "matched_role, summary, recommendations, and confidence. "
        f"Resume text:\n{text[:6000]}"
    )


def _call_gemini(text: str) -> Dict[str, object] | None:
    """Use Gemini to produce a richer analysis when an API key is available."""
    api_key = settings.GEMINI_API_KEY
    if not api_key:
        return None

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(_build_gemini_prompt(text))
        content = getattr(response, "text", "")
        if not content:
            return None

        cleaned = content.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.strip("`\n")
        return {
            "matched_role": "AI-Generated Match",
            "summary": cleaned[:500],
            "recommendations": ["Review the AI summary for role fit and growth opportunities."],
            "confidence": 90,
        }
    except Exception:
        return None


def analyze_resume_text(text: str) -> Dict[str, object]:
    """Perform a lightweight retrieval-style analysis of a resume.

    This function acts as a small RAG-inspired service by comparing the resume text
    against a curated set of role-specific documents. When a Gemini API key is
    configured, the function uses it to produce a richer AI summary and
    recommendations.
    """
    gemini_result = _call_gemini(text)
    if gemini_result is not None:
        return gemini_result

    normalized = _normalize_text(text)
    query_tokens = _tokenize(normalized)

    if not query_tokens:
        return {
            "matched_role": "Generalist",
            "summary": "No meaningful resume content was detected.",
            "recommendations": [
                "Add a detailed work experience section to improve matching.",
            ],
            "confidence": 0,
        }

    scores: Dict[str, int] = {}
    for role, documents in DOCUMENTS.items():
        score = sum(_score_document(query_tokens, document) for document in documents)
        scores[role] = score

    matched_role = max(scores, key=scores.get) if scores else "Generalist"
    confidence = min(95, 55 + scores[matched_role] * 10)

    if scores[matched_role] == 0:
        matched_role = "Generalist"
        confidence = 40

    summary = (
        f"This resume appears to align most closely with {matched_role}. "
        f"The content shows strong relevance to the role's core responsibilities and skill areas."
    )

    recommendations = [
        f"Highlight achievements that map directly to {matched_role} responsibilities.",
        "Add measurable outcomes such as projects shipped, metrics improved, or users impacted.",
        "Refine your summary section to emphasize your strongest technical or product strengths.",
    ]

    if matched_role == "Generalist":
        recommendations = [
            "Add role-specific keywords such as Python, React, SQL, or product management terms.",
            "Expand your experience section with clearer responsibilities and achievements.",
        ]

    return {
        "matched_role": matched_role,
        "summary": summary,
        "recommendations": recommendations,
        "confidence": confidence,
    }


def analyze_resume_file(file_path: Path) -> Dict[str, object]:
    """Read a text file from disk and analyze it with the same RAG-style logic."""
    text = file_path.read_text(encoding="utf-8", errors="ignore")
    return analyze_resume_text(text)
