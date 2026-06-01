import matplotlib.pyplot as plt

# Read results
with open("evaluation/hr_results.txt") as f:
    lines = f.readlines()

baseline_hr = float(lines[0].split(":")[1])
corrected_hr = float(lines[1].split(":")[1])

labels = ["Baseline LLM", "Self-Corrected LLM"]
values = [baseline_hr, corrected_hr]

plt.bar(labels, values)
plt.ylabel("Hallucination Rate")
plt.title("Hallucination Rate Reduction Using Self-Correction")
plt.ylim(0, 1)

plt.show()
