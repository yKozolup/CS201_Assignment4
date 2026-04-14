import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df = pd.read_csv("random_walk.csv")
# dfnew = pd.to_csv(df)
df.columns = ["step", "x", "y"]
df["distance"] = np.sqrt(df["x"] ** 2 + df["y"] **2)
mean_dist = df["distance"].mean()
max_dist = df["distance"].max()
print(f"Максимальна відстань: {max_dist:.4f}")
print(f"Середня відстань:     {mean_dist:.4f}")
filtered_df = df[df["distance"] > mean_dist].copy()
print(filtered_df.to_string(index=False))
filtered_df.to_json("filtered_walk.json", orient = "records", indent = 2)
fig, ax = plt.subplots(figsize=(9, 7))
ax.plot(df["x"], df["y"], color="#4C72B0", linewidth = 1.2, alpha = 0.75, label = "trajectory")
ax.scatter(df["x"].iloc[0], df["y"].iloc[0],
           color = "blue", s=120, marker="o",
           label = f"start ({df['x'].iloc[0]:.0f}, {df['y'].iloc[0]:.0f})")
ax.scatter(df["x"].iloc[-1], df["y"].iloc[-1],
           color="yellow", s=120, marker="X",
           label=f"end ({df['x'].iloc[-1]:.2f}, {df['y'].iloc[-1]:.2f})")
ax.set_title("Траєкторія випадкового блукання", fontsize=15, fontweight="bold")
ax.set_xlabel("Координата X")
ax.set_ylabel("Координата Y")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.savefig("random_walk_trajectory.png", dpi=150)
plt.show()