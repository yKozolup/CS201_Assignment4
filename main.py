import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import json


# pandas?
df = pd.read_csv('random_walk.csv')
df['distance'] = np.linalg.vector_norm(df[['x','y']], axis=1)

# pandas
avg = df['distance'].mean()
max_d = df['distance'].max()
min_d = df['distance'].min()
print(f"{avg} is mean, {max_d} is max, {min_d} is min")
good = df[df['distance'] > avg]
print(f"edge cases are:\n {good[['step','distance']]}")

# json
with open('filtered_walk.json', 'w') as f_w:
    good.to_json("filtered_walk.json", orient="records", indent=4)


# matplotlib
plt.plot(df['x'], df['y'], color='red',  label='y(x) dependency')
first_and_last = df[(df['step'] == 1) | (df['step'] == 300)]
plt.plot(first_and_last['x'],first_and_last['y'], color='green', marker='o', linestyle='none',label='first and last step')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.show()