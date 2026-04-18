import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def main():

    df = pd.read_csv("random_walk.csv") #Зчитування даних з CSV у DataFrame
    df["distance"] = np.sqrt(df["x"] ** 2 + df["y"] ** 2) #Векторне обчислення евклідової відстані

if __name__ == "__main__":
    main()