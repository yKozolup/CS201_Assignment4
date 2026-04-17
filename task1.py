import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
DataFrame = pd.read_csv('random_walk.csv')
print(DataFrame.head())
DataFrame['distance'] = np.sqrt(DataFrame['x']**2 + DataFrame['y']**2)
max = DataFrame['distance'].max()
mean = DataFrame['distance'].mean()
print(f"Максимальна відстань від центру: {max}")
print(f"Середня відстань від центру: {mean}")
DataFrame_filtered = DataFrame[DataFrame['distance'] > mean]
print(DataFrame_filtered.head())
DataFrame_filtered.to_json('filtered_walk.json', orient='records', indent=4)

plt.figure(figsize=(8, 6))
plt.plot(DataFrame["x"], DataFrame["y"], label="Траєкторія")
plt.title('Траєкторія блукання')
plt.xlabel('x')
plt.ylabel('y')
plt.scatter(DataFrame['x'].iloc[0], DataFrame['y'].iloc[0], color='green', s=50, label='Початок (0,0)', zorder=5)
plt.scatter(DataFrame['x'].iloc[-1], DataFrame['y'].iloc[-1], color='red', s=50, label='Кінець блукання', zorder=5, )
plt.legend()
plt.show()

