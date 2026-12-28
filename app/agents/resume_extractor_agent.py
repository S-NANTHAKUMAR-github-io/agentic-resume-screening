from app.llm import ask_llm
from app.prompts import EXTRACT_CANDIDATE_DETAILS


def analyze_resume(text: str) -> str:
    """Extract candidate details from resume text as JSON."""
    result = ask_llm(EXTRACT_CANDIDATE_DETAILS.format(resume_text=text))
    print("Resume Extractor Agent:", result)
    return result
