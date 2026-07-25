from app.services.rag_service import analyze_resume_text


def test_analyze_resume_text_returns_recommendations():
    result = analyze_resume_text(
        "I have experience in Python, FastAPI, SQL, and machine learning."
    )

    assert result["matched_role"]
    assert result["summary"]
    assert result["recommendations"]
    assert len(result["recommendations"]) >= 1
