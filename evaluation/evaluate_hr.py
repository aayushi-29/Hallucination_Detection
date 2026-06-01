import sys
import os

# Add project root to path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(PROJECT_ROOT)

from src.llm import generate_answer
from src.self_corrector import self_correct

THRESHOLD = 0.4

with open("data/test_questions.txt") as f:
    questions = [q.strip() for q in f.readlines() if q.strip()]

baseline_hallucinated = 0
corrected_hallucinated = 0

for q in questions:
    # Baseline (no correction)
    base_answer = generate_answer(q)
    _, base_score = self_correct(q)
    if base_score > THRESHOLD:
        baseline_hallucinated += 1

    # Self-corrected
    _, corrected_score = self_correct(q)
    if corrected_score > THRESHOLD:
        corrected_hallucinated += 1

baseline_hr = baseline_hallucinated / len(questions)
corrected_hr = corrected_hallucinated / len(questions)

# Save results
with open("evaluation/hr_results.txt", "w") as f:
    f.write(f"Baseline HR: {baseline_hr}\n")
    f.write(f"Corrected HR: {corrected_hr}\n")

print("Baseline HR:", round(baseline_hr, 2))
print("Corrected HR:", round(corrected_hr, 2))
