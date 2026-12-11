import requests
import pandas as pd
import matplotlib.pyplot as plt

response = requests.get("http://127.0.0.1:8000/scores", timeout=10)
response.raise_for_status()
records = response.json()

scores = pd.DataFrame(records)
average = scores["score"].mean()
print(scores)
print(f"Average score: {average:.2f}/100")

fig, ax = plt.subplots(figsize=(8, 4))

ax.bar(scores["student"], scores["score"], color="steelblue")
ax.axhline(average, color="darkorange", linestyle="--",
           label=f"Average: {average:.2f}")

ax.set_title("Student scores")
ax.set_ylabel("Score out of 100")
ax.set_ylim(0, 100)
ax.legend()

fig.tight_layout()
fig.savefig("student_scores.png", dpi=150)
plt.close(fig)