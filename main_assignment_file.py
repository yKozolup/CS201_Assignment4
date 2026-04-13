import numpy as np
import matplotlib as plt
import pandas as pd

df = pd.read_csv("random_walk.csv")

df["distance"] = round((df["x"]**2 + df["y"]**2)**0.5, 2)
print(df.head())