import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('random_walk.csv')
df['distance'] = (df['x']**2 + df['y']**2)**0.5


max_distance = round(df["distance"].max(), 3)
mean_distance = round(df["distance"].mean(), 3)
print(max_distance)
print(mean_distance)


filtrated = df[df["distance"] > mean_distance]
print(filtrated)
filtrated.to_json('filtered_walk.json', orient='records')
