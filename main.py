import pandas as pd
import matplotlib.pyplot as plt

text = pd.read_csv("random_walk.csv")
text["Distance"] = ((text["x"])**2 + (text["y"])**2)**0.5
biggest = text["Distance"].max()
mean = text["Distance"].mean()
# print(biggest, mean)
filtered_data = text[text["Distance"] > mean]
filtered_data.to_json('filtered_walk.json', orient='records', indent=4)

plt.figure(figsize=(10, 6), num="Assignment | f(x) = y", facecolor="#f0f0f0")
plt.plot(text["x"], text["y"], color="black", label="Траєкторія")
plt.title("Графік залежності x від y")
plt.xlabel("Змінна х")
plt.ylabel("Змінна y")
start_x = text["x"].iloc[0]
start_y = text["y"].iloc[0]
plt.scatter(start_x, start_y, color="green", s=100, marker="*", label="Початок", zorder=5)
end_x = text["x"].iloc[-1]
end_y = text["y"].iloc[-1]
plt.scatter(end_x, end_y, color="pink", s=100, marker="*", label="Кінець", zorder=5)
plt.legend(title="Проілюстровано дані з файлу")
plt.grid()
plt.show()
