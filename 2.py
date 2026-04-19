import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_json('filtered_walk.json')
plt.figure(figsize=(8,5))
plt.plot(df['x'], df['y'], color='black', linewidth=1, alpha=0.7)
plt.xlabel('x')
plt.ylabel('y')
plt.scatter(df['x'].iloc[0], df['y'].iloc[0], color='pink', zorder=5),
plt.scatter(df['x'].iloc[-1], df['y'].iloc[-1], color='green', zorder=5),
plt.title('Trajectory Random Walk')
plt.legend(['Trajectory'])
plt.xlabel('x', fontsize=15)
plt.ylabel('y', fontsize=15)
plt.text(df['x'].iloc[0] + 1, df['y'].iloc[0] +1, 'Start')
plt.text(df['x'].iloc[-1] + 1, df['y'].iloc[-1] +1, 'End')
plt.grid(True)
plt.show()