import numpy as np
import pandas as pd

df = pd.read_csv("random_walk.csv")
df["distance"] = np.sqrt(df["x"] ** 2 + df["y"] ** 2)
max_distance = df["distance"].max()
mean_distance = df["distance"].mean()
filtered_df = df[df["distance"] > mean_distance]

print(f"Max distance: {max_distance}")
print(f"Mean distance: {mean_distance}")
print(filtered_df)

filtered_df.to_json("filtered_df.json", orient="records", indent=4)