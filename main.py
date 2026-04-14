import pandas as pd
import matplotlib.pyplot as plt

rw=pd.read_csv("random_walk.csv")
rw["distance"]=(rw["x"]**2+rw["y"]**2)**0.5

max_dist = rw["distance"].max()
avg_dist = rw["distance"].mean()

print(f"Maximal dist is: {max_dist}")
print(f"Average dist is: {avg_dist}")

plt.figure(figsize=(8, 4))
