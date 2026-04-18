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

    fig, ax = plt.subplots(figsize=(9, 7)) #Візуалізація траєкторії

    #Сама лінія блукання
    ax.plot(
        df["x"], df["y"],
        color="#4c72b0",
        linewidth=1.1,
        alpha=0.85,
        label="Траєкторія блукання",
    )

    start = df.iloc[0] #Стартова точка, зелене коло
    ax.scatter(
        start["x"], start["y"],
        color="#2ca02c",
        s=160,
        zorder=5,
        edgecolor="black",
        label=f"Старт ({start['x']:.0f}, {start['y']:.0f})",
    )

    end = df.iloc[-1] #Кінцева точка, червоний хрестик
    ax.scatter(
        end["x"], end["y"],
        color="#d62728",
        s=180,
        zorder=5,
        marker="X",
        edgecolor="black",
        label=f"Фініш ({end['x']:.2f}, {end['y']:.2f})",
    )

    #Осі координат
    ax.axhline(0, color="gray", linewidth=0.6, linestyle="--", alpha=0.6)
    ax.axvline(0, color="gray", linewidth=0.6, linestyle="--", alpha=0.6)

    ax.set_title("Двовимірне випадкове блукання", fontsize=14)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="best")
    ax.set_aspect("equal", adjustable="datalim")

    plt.tight_layout()
    plt.savefig("random_walk_plot.png", dpi=150)
    plt.show()


main()