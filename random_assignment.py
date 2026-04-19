import pandas as pd
import csv
import matplotlib.pyplot as plt

def euclidean_dist(x, y):
    return round((x**2 + y**2)**0.5, 2)

with open("random_walk.csv", "r", encoding='utf-8') as file:
    reader = csv.reader(file)
    next(reader)
    rows = list(reader)

steps = [int(row[0]) for row in rows]
xs = [int(row[1]) for row in rows]
ys = [int(row[2]) for row in rows]

df = pd.DataFrame({
    'step': steps,
    'x': xs,
    'y': ys
})

df['distance'] = euclidean_dist(df['x'], df['y'])

mean_value = round(df['distance'].mean(), 2)
max_value = df['distance'].max()

print(f"Mean value: {mean_value}, Max value: {max_value}")

filtered = df[df['distance'] > mean_value]
print(filtered)

filtered.to_json('filtered_walk.json', orient='records', indent=2)

js = pd.read_csv('random_walk.csv')

plt.plot(js['x'], js['y'], color='black', label="Path")
plt.grid(True, color='gray', linestyle='--', linewidth=0.5, alpha=0.7)
plt.title("Random walk graph")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.plot(0, 0, marker='.', color='green', label="Start")
plt.plot(js['x'].iloc[-1], js['y'].iloc[-1], marker='.', color='red', label="Finish")
plt.annotate("(0, 0)", (0, 0), xytext=(-2, 1))
plt.annotate(f"({js['x'].iloc[-1]}, {js['y'].iloc[-1]})", (js['x'].iloc[-1], js['y'].iloc[-1]), xytext=(js['x'].iloc[-1] + 1, js['y'].iloc[-1]))
plt.legend()
plt.show()