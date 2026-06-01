from transformers import pipeline

# Lightweight NER model (Python 3.14 compatible)
ner = pipeline(
    "ner",
    model="dslim/bert-base-NER",
    aggregation_strategy="simple"
)

def extract_claims(text):
    entities = ner(text)
    claims = []

    for ent in entities:
        if ent["entity_group"] in ["PER", "ORG", "LOC", "MISC"]:
            claims.append(ent["word"])

    return list(set(claims))


from src.llm import generate_answer
import re

def extract_triples(text):
    """
    Fast heuristic triple extraction for evaluation.
    Avoids LLM calls.
    """
    triples = []

    sentences = text.split(".")
    for s in sentences:
        words = s.strip().split()
        if len(words) >= 3:
            subject = words[0]
            relation = words[1]
            obj = " ".join(words[2:4])
            triples.append(f"({subject}, {relation}, {obj})")

    return triples

