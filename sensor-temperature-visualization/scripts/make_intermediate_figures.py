#!/usr/bin/env python3

# Author: Лада Косова

from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "daily_temperature_means.csv"
FIGURES = ROOT / "assets" / "figures"

LOCATION_PROFILES = {
    "Тункинская долина": "tunka-valley",
    "Боргойская степь (termocosa)": "borgoy-steppe-termocosa",
    "Боргойская степь (termostatica)": "borgoy-steppe-termostatica",
}


def temperature_limits(frame):
    return frame["temp_mean_c"].min(), frame["temp_mean_c"].max()


def plot_location(frame, location, output_path):
    matrix = frame.pivot(index="date", columns="depth_cm", values="temp_mean_c")
    minimum, maximum = temperature_limits(frame)
    start = frame["date"].min().strftime("%Y-%m-%d")
    end = frame["date"].max().strftime("%Y-%m-%d")
    fig, ax = plt.subplots(figsize=(12, 5))
    mesh = ax.pcolormesh(
        matrix.index,
        matrix.columns,
        matrix.T,
        shading="nearest",
        cmap="RdYlBu_r",
        vmin=minimum,
        vmax=maximum,
    )
    ax.invert_yaxis()
    ax.set_title(f"{location} — среднесуточная температура")
    ax.set_xlabel("Дата")
    ax.set_ylabel("Глубина датчика, см")
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    colorbar = fig.colorbar(mesh, ax=ax, pad=0.02)
    colorbar.set_label("Температура, °C")
    fig.autofmt_xdate()
    fig.text(
        0.01,
        0.01,
        f"Период: {start} — {end}. Дневные средние по валидным наблюдениям; "
        "пустые ячейки — пропуски.",
        ha="left",
        va="bottom",
        fontsize=9,
    )
    fig.savefig(output_path)
    plt.close(fig)
    return fig


def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    data = pd.read_csv(DATA, parse_dates=["date"])
    pdf_path = FIGURES / "temperature-heatmaps-intermediate.pdf"

    with PdfPages(pdf_path) as pdf:
        for location, frame in data.groupby("location", sort=False):
            slug = LOCATION_PROFILES[location]
            start = frame["date"].min().strftime("%Y%m%d")
            end = frame["date"].max().strftime("%Y%m%d")
            output_path = FIGURES / f"{slug}-temperature-heatmap-{start}-{end}.png"
            figure = plot_location(frame, location, output_path)
            pdf.savefig(figure)
            print(output_path.relative_to(ROOT))

    print(pdf_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
