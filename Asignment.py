import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('random_walk.csv')
df['distance'] = (df['x']**2 + df['y']**2)**0.5


max_distance = round(df["distance"].max(), 3)
mean_distance = round(df["distance"].mean(), 3)
print(f"Максимальне значення = {max_distance}")
print(f"Середнє значення = {mean_distance}")


filtered = df[df["distance"] > mean_distance]
print(filtered)
filtered.to_json('filtered_walk.json', orient='records')


plt.figure(figsize=(8, 4), facecolor= 'skyblue')
plt.plot(df['x'], df['y'], color='green', marker='.', linestyle='--', markersize=5, alpha=0.5)
plt.title("Траєкторія випадкового блукання")
plt.xlabel("Координата Х")
plt.ylabel("Координата У")
plt.scatter(0, 0, color='green', label='Початок')
plt.scatter(df['x'].iloc[-1], df['y'].iloc[-1], color='red', label='Кінець')
plt.grid(True)
plt.legend()
plt.show()