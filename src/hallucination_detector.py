from src.verifier import verify_triple

from src.verifier import verify_triple

def hallucination_score(triples):
    # If no triples → medium uncertainty, not constant
    if not triples:
        return 0.5

    verified = 0
    for t in triples:
        if verify_triple(t):
            verified += 1

    score = 1 - (verified / len(triples))
    return round(score, 2)
