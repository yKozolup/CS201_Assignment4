import pandas as pd
import matplotlib.pyplot as plt

rw=pd.read_csv("random_walk.csv")
rw["distance"]=(rw["x"]**2+rw["y"]**2)**0.5

max_dist = rw["distance"].max()
avg_dist = rw["distance"].mean()

print(f"Maximal dist is: {max_dist}")
print(f"Average dist is: {avg_dist}")

filtered_rw = rw[rw['distance'] > avg_dist]
print(f"Filtered data: {filtered_rw}")

filtered_rw.to_json("filtered_walk.json", orient="records", indent=4)
