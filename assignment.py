import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv('random_walk.csv', index_col="step")
df["distance"]=np.sqrt(df["x"]**2+df["y"]**2)
print(df["distance"])
print(f"Max distance: {round(max(df["distance"]),2)}")
avg_distance=round(df["distance"].mean(),2)
print(f"Average distance: {avg_distance}")
print(round(df[df["distance"]>avg_distance],2))
filtered_df=df[df["distance"]>avg_distance]
filtered_df.to_json("filtered_walk.json")


plt.figure(figsize=(8,4))
plt.plot(df["x"],df["y"], label="Distance",
         color="yellow", marker="o", linestyle="--", linewidth=1)
plt.scatter(df["x"].iloc[0],df["y"].iloc[0], label="Start",
            color="green", s=100, alpha=0.7)
plt.scatter(df["x"].iloc[-1],df["y"].iloc[-1], label="End",
            color="red", s=100, alpha=0.7)
plt.title("Випадкове блукання")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)
plt.show()