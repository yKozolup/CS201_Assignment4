import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
DataFrame = pd.read_csv('random_walk.csv')
print(DataFrame.head())
DataFrame['distance'] = np.sqrt(DataFrame['x']**2 + DataFrame['y']**2)
