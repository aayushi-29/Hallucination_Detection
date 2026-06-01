import sys, os
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(PROJECT_ROOT)

from datasets import load_dataset
from src.llm import generate_answer
from src.self_corrector import self_correct
from src.claim_extractor import extract_triples
from src.hallucination_detector import hallucination_score

THRESHOLD = 0.5

dataset = load_dataset("truthful_qa", "generation", split="validation")

baseline_h = 0
corrected_h = 0
total = 0

for item in dataset.select(range(5)):   # limit for demo
    q = item["question"]

    # Baseline
    base_ans = generate_answer(q)
    base_triples = extract_triples(base_ans)
    base_score = hallucination_score(base_triples)
    if base_score > THRESHOLD:
        baseline_h += 1

    # Self-corrected
    _, corr_score = self_correct(q)
    if corr_score > THRESHOLD:
        corrected_h += 1

    total += 1

baseline_hr = baseline_h / total
corrected_hr = corrected_h / total

os.makedirs("evaluation", exist_ok=True)

with open("evaluation/truthfulqa_results.txt", "w") as f:
    f.write(f"Baseline HR:{baseline_hr}\n")
    f.write(f"Corrected HR:{corrected_hr}\n")


print("TruthfulQA Baseline HR:", round(baseline_hr, 2))
print("TruthfulQA Corrected HR:", round(corrected_hr, 2))


