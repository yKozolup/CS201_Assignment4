import pandas as pd
import matplotlib.pyplot as plt

rw=pd.read_csv("random_walk.csv")
rw["distance"]=(rw["x"]**2+rw["y"]**2)**0.5

max_dist = rw["distance"].max()
avg_dist = rw["distance"].mean()

print(f"Maximal dist is: {max_dist}")
print(f"Average dist is: {avg_dist}")

filtered_rw = rw[rw['distance'] > avg_dist]
print(f"Filtered data: {filtered_rw}")

filtered_rw.to_json("filtered_walk.json", orient="records", indent=4)

plt.figure(figsize=(8, 4))
plt.plot(rw["x"], rw["y"], color="black", alpha=0.6, label="Траєкторія блукання")
plt.scatter(0, 0, color="green", marker="o", s=50, label="Старт (0,0)", zorder=5)

end_x = rw["x"].iloc[-1]
end_y = rw["y"].iloc[-1]
plt.scatter(end_x, end_y, color="red", marker="X", s=50, label="Фініш", zorder=5)

plt.title("Модель випадкового блукання", fontsize=14)
plt.xlabel("Коорд X")
plt.ylabel("Коорд Y")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.show()