import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_json('filtered_walk.json')
plt.figure(figsize=(8,5))
plt.plot(df['x'], df['y'], color='black')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Trajectory Random Walk')
plt.legend(['Trajectory'])
plt.xlabel('x', fontsize=15)
plt.ylabel('y', fontsize=15)
plt.grid(True)
plt.show()