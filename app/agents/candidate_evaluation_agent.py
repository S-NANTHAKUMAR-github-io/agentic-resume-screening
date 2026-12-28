from app.llm import ask_llm
from app.prompts import CANDIDATE_EVALUATION


def evaluate_candidate(candidate_details: str, jd: str) -> str:
    """Decide Selected/Rejected by comparing the candidate with the JD."""
    result = ask_llm(CANDIDATE_EVALUATION.format(resume_json=candidate_details, jd_json=jd))
    print("Candidate Evaluation Agent:", result)
    return result
