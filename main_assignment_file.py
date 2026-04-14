import numpy as np
import matplotlib.pyplot as plt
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

plt.figure(figsize=(8, 4))
plt.title("Випадкове блукання")
plt.xlabel("x")
plt.ylabel("y")
plt.scatter(df.head(1)["x"], df.head(1)["y"], label="початок", color='red', s=50)
plt.scatter(df.tail(1)["x"], df.tail(1)["y"], label="кінець", color='blue', s=50)
plt.plot(df["x"], df["y"],
         marker = "", color="green", label="шлях", linewidth=1)
plt.legend()
plt.show()