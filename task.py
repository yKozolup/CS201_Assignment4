import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv("random_walk.csv")

def walk_distance(step): #рахує відстань від центру за піфагором
    distance = np.sqrt(df.loc[step, "x"]**2 + df.loc[step, "y"]**2)
    return distance

df["distance"] = walk_distance(df["step"])

max_distance = np.max(df["distance"])
avrg_distance = np.average(df["distance"])
print(f"Максимальна відстань від початку: {max_distance}")
print(f"Середня відстань від початку: {avrg_distance}")

df_filtered = df[df["distance"]>avrg_distance]
print(df_filtered.head()) #повертає перші 5 рядків відфільтрованої таблиці
df_filtered.to_json("random_walk_filtered.json", orient='records', indent=2)

# df_json = pd.read_json("random_walk_filtered.json")
# print(df_json.head())
#перевірка що random_walk_filtered.json є

plt.figure(figsize=(8,4))
plt.plot(df["x"], df["y"], color="steelblue", label="Траєкторія")
plt.scatter(df["x"].iloc[0], df["y"].iloc[0], color="green", marker="s", label="Початкова точка")
plt.scatter(df["x"].iloc[-1], df["y"].iloc[-1], color="red", marker="s", label="Кінцева точка")
plt.xlabel("Відстань по х")
plt.ylabel("Відстань по y")
plt.title("Траєкторія випадкового руху")
plt.legend()
plt.grid(True)
plt.show()