import numpy as np
import matplotlib as plt
import pandas as pd
import csv
import json

df = pd.read_csv("random_walk.csv")

df["distance"] = round((df["x"]**2 + df["y"]**2)**0.5, 2)
print(df.head())
df_stats = df["distance"].describe()
print(f"Середня відстань від центру: {df_stats["mean"]}\n"
      f"Максимальна відстань від центру: {df_stats["max"]}")
big_distance = df[df["distance"] > df_stats["mean"]]
print(big_distance)
big_distance.to_json("filtered_walk.json", orient="records", indent=4) #цей метод to_json підказав ШІ
