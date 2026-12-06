
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

OUTPUT_FOLDER = (
    Path(__file__).resolve().parent.parent
    / "static" / "images"
)

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)


def create_daily_consumption_chart(df):
    daily = df.set_index("tstp").resample("D")[
        "energy(kWh/hh)"
    ].sum()

    plt.figure(figsize=(12, 5))
    plt.plot(daily.index, daily.values)
    plt.title("Daily Smart Meter Energy Consumption")
    plt.xlabel("Date")
    plt.ylabel("Energy Consumption (kWh)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    path = OUTPUT_FOLDER / "daily_consumption.png"
    plt.savefig(path)
    plt.close()
    return str(path)


def create_energy_distribution_chart(df):
    plt.figure(figsize=(10, 5))
    plt.hist(
        df["energy(kWh/hh)"].dropna(),
        bins=30,
        edgecolor="black"
    )
    plt.title("Distribution of Smart Meter Energy Consumption")
    plt.xlabel("Energy Consumption (kWh)")
    plt.ylabel("Frequency")
    plt.tight_layout()

    path = OUTPUT_FOLDER / "energy_distribution.png"
    plt.savefig(path)
    plt.close()
    return str(path)


def create_meter_comparison_chart(df):
    meter_data = (
        df.groupby("LCLid")["energy(kWh/hh)"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(12, 6))
    meter_data.plot(kind="bar")
    plt.title("Top 10 Smart Meters by Total Energy Consumption")
    plt.xlabel("Smart Meter ID")
    plt.ylabel("Total Energy Consumption (kWh)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    path = OUTPUT_FOLDER / "meter_comparison.png"
    plt.savefig(path)
    plt.close()
    return str(path)


def create_all_charts(df):
    return [
        create_daily_consumption_chart(df),
        create_energy_distribution_chart(df),
        create_meter_comparison_chart(df)
    ]


import matplotlib.animation as animation


def create_daily_animation(df):
    daily = df.set_index("tstp").resample("D")[
        "energy(kWh/hh)"
    ].sum().dropna()

    daily = daily.head(30)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.set_title("Animated Daily Energy Consumption")
    ax.set_xlabel("Date")
    ax.set_ylabel("Energy Consumption (kWh)")
    ax.set_ylim(0, max(daily.max() * 1.1, 1))

    line, = ax.plot([], [], marker="o")

    def update(frame):
        x = daily.index[:frame + 1]
        y = daily.values[:frame + 1]
        line.set_data(x, y)
        ax.set_xlim(daily.index.min(), daily.index.max())
        ax.tick_params(axis="x", rotation=45)
        return line,

    ani = animation.FuncAnimation(
        fig, update, frames=len(daily),
        interval=300, blit=False
    )

    path = Path(__file__).resolve().parent.parent / "static" / "animations" / "daily_consumption.gif"
    ani.save(path, writer="pillow", fps=3)
    plt.close(fig)

    return str(path)


def create_meter_animation(df):
    meter_data = (
        df.groupby("LCLid")["energy(kWh/hh)"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    fig, ax = plt.subplots(figsize=(9, 5))

    def update(frame):
        ax.clear()

        values = meter_data.iloc[:frame + 1]

        ax.bar(values.index, values.values)
        ax.set_title("Animated Top 5 Smart Meter Consumption")
        ax.set_xlabel("Smart Meter ID")
        ax.set_ylabel("Total Energy Consumption (kWh)")
        ax.tick_params(axis="x", rotation=30)

    ani = animation.FuncAnimation(
        fig,
        update,
        frames=len(meter_data),
        interval=800,
        repeat=False
    )

    path = (
        Path(__file__).resolve().parent.parent
        / "static" / "animations"
        / "meter_consumption.gif"
    )

    ani.save(path, writer="pillow", fps=1)
    plt.close(fig)

    return str(path)
