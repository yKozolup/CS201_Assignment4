import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df = pd.read_csv("random_walk.csv")
# dfnew = pd.to_csv(df)
df.columns = ["step", "x", "y"]
df["distance"] = (df["x"] ** 2 + df["y"] **2)**0.5
m = df["distance"].mean()
max = df["distance"].max()
print(df[df["distance"] > m])