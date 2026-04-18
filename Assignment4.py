import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def main():

    df = pd.read_csv("random_walk.csv") #Зчитування даних з CSV у DataFrame
    df["distance"] = np.sqrt(df["x"] ** 2 + df["y"] ** 2) #Векторне обчислення евклідової відстані

    max_dist = df["distance"].max() #Ключові статистики траєкторії
    avg_dist = df["distance"].mean()
    print(f"Максимальна відстань від центру: {max_dist:.4f}")
    print(f"Середня відстань від центру: {avg_dist:.4f}")

    filtered = df[df["distance"] > avg_dist].reset_index(drop=True) #Фільтрація: кроки, де блукач відійшов далі за середню відстань

    print(f"\nКроків зі значним відхиленням: {len(filtered)} з {len(df)}")
    print("\nТочки значних відхилень:")
    print(filtered.to_string(index=False))

    filtered.to_json(
        "filtered_walk.json",
        orient="records",
        indent=2,
        force_ascii=False,
    ) #Експорт у JSON
    print("\nВідфільтровані дані збережено у filtered_walk.json")

if __name__ == "__main__":
    main()