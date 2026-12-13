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
    fig.savefig(output_path, metadata={"Author": "Лада Косова"})
    plt.close(fig)
    return fig


def plot_location_lines(frame, location, output_path):
    """Нарисовать температуру как линии: одна непрерывная линия — одна глубина."""
    matrix = frame.pivot(index="date", columns="depth_cm", values="temp_mean_c")
    depths = sorted(matrix.columns)
    start = frame["date"].min().strftime("%Y-%m-%d")
    end = frame["date"].max().strftime("%Y-%m-%d")
    palette = plt.get_cmap("turbo", len(depths))

    fig, ax = plt.subplots(figsize=(14, 7.5))
    for position, depth in enumerate(depths):
        color = palette(position / max(len(depths) - 1, 1))
        ax.plot(
            matrix.index,
            matrix[depth],
            label=f"{depth} см",
            color=color,
            linewidth=1.5,
            alpha=0.92,
        )

    ax.set_title(f"{location} — температура по глубинам")
    ax.set_xlabel("Дата")
    ax.set_ylabel("Температура, °C")
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    ax.legend(
        title="Глубина датчика",
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
    )
    fig.autofmt_xdate()
    fig.text(
        0.01,
        0.01,
        f"Период: {start} — {end}. Дневные средние по валидным наблюдениям; "
        "пропущенные дни не соединяются.",
        ha="left",
        va="bottom",
        fontsize=9,
    )
    fig.savefig(output_path, metadata={"Author": "Лада Косова"})
    plt.close(fig)
    return fig


def plot_location_amplitudes(frame, location, output_path):
    """Нарисовать полную температурную амплитуду на каждой глубине."""
    amplitudes = (
        frame.groupby("depth_cm")
        .agg(
            maximum_temperature_c=("temp_max_c", "max"),
            minimum_temperature_c=("temp_min_c", "min"),
        )
        .sort_index()
    )
    amplitudes["amplitude_k"] = (
        amplitudes["maximum_temperature_c"] - amplitudes["minimum_temperature_c"]
    )
    start = frame["date"].min().strftime("%Y-%m-%d")
    end = frame["date"].max().strftime("%Y-%m-%d")

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(
        amplitudes.index,
        amplitudes["amplitude_k"],
        color="#1976d2",
        marker="o",
        markersize=6,
        linewidth=2,
        alpha=0.94,
    )
    for depth, row in amplitudes.iterrows():
        ax.annotate(
            f"{row['amplitude_k']:.1f} K",
            (depth, row["amplitude_k"]),
            textcoords="offset points",
            xytext=(0, 9),
            ha="center",
            fontsize=9,
        )

    ax.set_title(f"{location} — амплитуда температуры по глубинам")
    ax.set_xlabel("Глубина датчика, см")
    ax.set_ylabel("Амплитуда, K")
    ax.set_xticks(amplitudes.index)
    ax.margins(x=0.04)
    fig.text(
        0.01,
        0.01,
        f"Период: {start} — {end}. Разница между максимумом и минимумом за весь "
        "период по валидным наблюдениям; разница °C численно равна разнице K.",
        ha="left",
        va="bottom",
        fontsize=9,
    )
    fig.savefig(output_path, metadata={"Author": "Лада Косова"})
    plt.close(fig)
    return fig


def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    data = pd.read_csv(DATA, parse_dates=["date"])
    heatmap_pdf_path = FIGURES / "temperature-heatmaps-intermediate.pdf"
    heatmap_metadata = {
        "Author": "Лада Косова",
        "Title": "Temperature heatmaps by depth",
    }

    with PdfPages(heatmap_pdf_path, metadata=heatmap_metadata) as pdf:
        for location, frame in data.groupby("location", sort=False):
            slug = LOCATION_PROFILES[location]
            start = frame["date"].min().strftime("%Y%m%d")
            end = frame["date"].max().strftime("%Y%m%d")
            output_path = FIGURES / f"{slug}-temperature-heatmap-{start}-{end}.png"
            figure = plot_location(frame, location, output_path)
            pdf.savefig(figure)
            print(output_path.relative_to(ROOT))

    print(heatmap_pdf_path.relative_to(ROOT))

    line_pdf_path = FIGURES / "temperature-lines-intermediate.pdf"
    line_metadata = {"Author": "Лада Косова", "Title": "Temperature lines by depth"}
    with PdfPages(line_pdf_path, metadata=line_metadata) as pdf:
        for location, frame in data.groupby("location", sort=False):
            slug = LOCATION_PROFILES[location]
            start = frame["date"].min().strftime("%Y%m%d")
            end = frame["date"].max().strftime("%Y%m%d")
            output_path = FIGURES / f"{slug}-temperature-lines-{start}-{end}.png"
            figure = plot_location_lines(frame, location, output_path)
            pdf.savefig(figure)
            print(output_path.relative_to(ROOT))

    print(line_pdf_path.relative_to(ROOT))

    amplitude_pdf_path = FIGURES / "temperature-amplitude-intermediate.pdf"
    amplitude_metadata = {
        "Author": "Лада Косова",
        "Title": "Temperature amplitude by depth",
    }
    with PdfPages(amplitude_pdf_path, metadata=amplitude_metadata) as pdf:
        for location, frame in data.groupby("location", sort=False):
            slug = LOCATION_PROFILES[location]
            start = frame["date"].min().strftime("%Y%m%d")
            end = frame["date"].max().strftime("%Y%m%d")
            output_path = FIGURES / f"{slug}-temperature-amplitude-{start}-{end}.png"
            figure = plot_location_amplitudes(frame, location, output_path)
            pdf.savefig(figure)
            print(output_path.relative_to(ROOT))

    print(amplitude_pdf_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
