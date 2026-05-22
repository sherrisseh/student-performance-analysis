import pandas as pd

df = pd.read_csv("data/exams.csv")

print(df.head())
print(df.info())
print(df.describe())
print("Average math score:", df["math score"].mean())
print("Average reading score:", df["reading score"].mean())
print("Average writing score:", df["writing score"].mean())
import matplotlib.pyplot as plt

# Histogram: Math scores
df["math score"].hist()

plt.title("Math Score Distribution")
plt.xlabel("Score")
plt.ylabel("Number of Students")

# Save graph image
plt.savefig("math_score_distribution.png")

# Show graph
plt.show()