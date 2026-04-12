import pandas as pd

df = pd.read_csv("random_walk.csv")

#new column that is calculated by finding distance from point (0,0) to the step in each row.
df["distance"] = (df["x"]**2 + df["y"]**2 )**0.5

maximum = max(df["distance"])
print(maximum)
mean = df["distance"].mean()
print(mean)