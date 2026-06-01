from src.llm import generate_answer
from src.claim_extractor import extract_claims
from src.hallucination_detector import hallucination_score

THRESHOLD = 0.4

def self_correct(query):
    initial_answer = generate_answer(query)
    claims = extract_claims(initial_answer)
    score = hallucination_score(claims)

    if score > THRESHOLD:
        correction_prompt = f"""
        The answer below may contain factual errors.
        Rewrite it using only correct and verified information.

        Answer:
        {initial_answer}
        """
        corrected = generate_answer(correction_prompt)
        return corrected, score

    return initial_answer, score
from src.claim_extractor import extract_triples
from src.hallucination_detector import hallucination_score


