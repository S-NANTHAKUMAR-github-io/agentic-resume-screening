from app.llm import ask_llm
from app.prompts import EXTRACT_JD_DETAILS


def analyze_jd(text: str) -> str:
    """Extract required skills and experience from JD text as JSON."""
    result = ask_llm(EXTRACT_JD_DETAILS.format(jd_text=text))
    print("JD Extractor Agent:", result)
    return result
