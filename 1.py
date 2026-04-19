
import pandas as pd
import numpy as np
df = pd.read_csv('random_walk.csv')
df['Distance'] = round((np.sqrt(df['x']**2 + df['y']**2)), 2)
max_dist = df.nlargest(1,'Distance')
mean_dist = round(np.mean(df['Distance']), 2)
sd = df[df['Distance'] > mean_dist]
print(f"Significant_deviations:{sd}")
print(f"Max Distance:{max_dist}")
print(f"Mean distance: {mean_dist}")
sd.to_json('filtered_walk.json', orient='records', indent=4)

