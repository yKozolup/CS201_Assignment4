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
