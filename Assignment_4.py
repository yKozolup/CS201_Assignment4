import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("random_walk.csv")

#new column that is calculated by finding distance from point (0,0) to the step in each row.
df["distance"] = (df["x"]**2 + df["y"]**2 )**0.5

maximum = max(df["distance"])
print(f' The maximum distance is: {maximum}')
mean = df["distance"].mean()
print(f' The mean distance is: {mean}')

#new data frame that consists of rows where distance is greater than mean
filtered_walk = df[df["distance"] > mean]
print('The table of steps with distance from (0,0) greater than the mean:')
print(filtered_walk)

df.to_json('filtered_walk.jsonl', orient='records', lines=True)

plt.figure(figsize=(10, 10))
plt.title("Trajectory of random wandering")
plt.xlabel("x")
plt.ylabel("y")

#graph plotting the trajectory of random wandering.
plt.plot(df["x"], df["y"], marker='o', label="trajectory", alpha=0.5)

#scatter graph for the starting point so it may be highlighted.
plt.scatter(df["x"].iloc[0], df["y"].iloc[0],
            color="green", s=100, label="starting point", zorder=5)

#scatter graph for the end point so it may be highlighted.
plt.scatter(df["x"].iloc[-1], df["y"].iloc[-1],
            color="red", s=100, label="end point", zorder=5)

plt.legend()
plt.show()




