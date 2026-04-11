import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("random_walk.csv")
df["distance"] = np.sqrt(df["x"] ** 2 + df["y"] ** 2)
max_distance = df["distance"].max()
mean_distance = df["distance"].mean()
filtered_df = df[df["distance"] > mean_distance]

print(f"Max distance: {max_distance}")
print(f"Mean distance: {mean_distance}")
print(filtered_df)

filtered_df.to_json("filtered_df.json", orient="records", indent=4)

plt.figure(figsize=(8,4))

plt.plot(df["x"], df["y"], label = "random walk")
plt.plot([0], [0], marker= "*", label = "starting point", color = "red")
plt.plot([-2], [-8], marker= "*", label = "starting point", color = "purple")
plt.xlabel("x coordinate")
plt.ylabel("y coordinate")
plt.legend()
plt.show()