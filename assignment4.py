import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("random_walk.csv")

df["distance"] = np.sqrt(df["x"] ** 2 + df["y"] ** 2)

max_distance = df["distance"].max()
avg_distance = df["distance"].mean()

print(f"Максимальна відстань від центру: {max_distance:.4f}")
print(f"Середня відстань від центру: {avg_distance:.4f}")

filtered_df = df[df["distance"] > avg_distance]

print("\nКроки, де distance > average distance:")
print(filtered_df)

filtered_df.to_json("filtered_walk.json", orient="records", indent=4)

plt.figure(figsize=(10, 6))
plt.plot(df["x"], df["y"], color="blue", linewidth=1.5, label="Trajectory")
plt.scatter(0, 0, color="green", s=100, marker="o", label="Start (0, 0)")
plt.scatter(df["x"].iloc[-1], df["y"].iloc[-1], color="red", s=100, marker="x", label="End")

plt.title("Random Walk Trajectory")
plt.xlabel("X coordinate")
plt.ylabel("Y coordinate")
plt.legend()
plt.grid(True)

plt.show()
