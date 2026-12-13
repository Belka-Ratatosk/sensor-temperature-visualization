import html
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "daily_temperature_means.csv"
REPORT_PATH = ROOT / "assets" / "reports" / "sensor-temperature-scientific-report-20241202-20261103.pdf"
OUTPUT_PATH = ROOT / "index.html"

FIGURES = [
    ("Температурная карта — Тункинская долина", "tunka-valley-temperature-heatmap-20241202-20261103.png"),
    ("График по глубинам — Тункинская долина", "tunka-valley-temperature-lines-20241202-20261103.png"),
    ("График амплитуд — Тункинская долина", "tunka-valley-temperature-amplitude-20241202-20261103.png"),
    ("Температурная карта — Боргойская степь, termocosa", "borgoy-steppe-termocosa-temperature-heatmap-20250919-20261103.png"),
    ("График по глубинам — Боргойская степь, termocosa", "borgoy-steppe-termocosa-temperature-lines-20250919-20261103.png"),
    ("График амплитуд — Боргойская степь, termocosa", "borgoy-steppe-termocosa-temperature-amplitude-20250919-20261103.png"),
    ("Температурная карта — Боргойская степь, termostatica", "borgoy-steppe-termostatica-temperature-heatmap-20250919-20261103.png"),
    ("График по глубинам — Боргойская степь, termostatica", "borgoy-steppe-termostatica-temperature-lines-20250919-20261103.png"),
    ("График амплитуд — Боргойская степь, termostatica", "borgoy-steppe-termostatica-temperature-amplitude-20250919-20261103.png"),
]


def figure_cards():
    cards = []
    for title, filename in FIGURES:
        safe_title = html.escape(title)
        cards.append(
            '<figure class="card">'
            f'<img src="assets/figures/{filename}" alt="{safe_title}" loading="lazy">'
            f"<figcaption>{safe_title}</figcaption>"
            "</figure>"
        )
    return "".join(cards)


def build_page():
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="author" content="Лада Косова">
  <title>Температурные карты и графики</title>
  <style>
    :root {{ color-scheme: light; --ink: #182430; --muted: #627082; --line: #d9e0eb; --background: #f4f7fb; --accent: #16697a; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; background: var(--background); color: var(--ink); font: 15px/1.5 system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }}
    header, main, footer {{ width: min(1440px, calc(100% - 32px)); margin: 0 auto; }}
    header {{ display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; padding: 24px 0; }}
    h1 {{ margin: 0; font-size: clamp(25px, 3.5vw, 37px); }}
    .header-links {{ display: flex; gap: 10px; flex-wrap: wrap; }}
    .data-link {{ display: inline-block; border: 1px solid var(--accent); border-radius: 999px; padding: 9px 18px; color: var(--accent); background: white; text-decoration: none; font-weight: 650; }}
    .gallery {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 18px; padding-bottom: 24px; }}
    .card {{ margin: 0; background: white; border: 1px solid var(--line); border-radius: 16px; overflow: hidden; }}
    .card img {{ display: block; width: 100%; aspect-ratio: 3 / 2; object-fit: contain; }}
    figcaption {{ padding: 12px 14px; color: var(--muted); font-size: 14px; }}
    footer {{ padding: 0 0 28px; color: var(--muted); font-size: 13px; }}
  </style>
</head>
<body>
  <header>
    <h1>Температурные карты и графики</h1>
    <span class="header-links">
      <a class="data-link" href="assets/reports/sensor-temperature-scientific-report-20241202-20261103.pdf" download>Скачать PDF</a>
      <a class="data-link" href="data/daily_temperature_means.csv" download>Данные (CSV)</a>
    </span>
  </header>
  <main class="gallery">{figure_cards()}</main>
  <footer>Период: 2024-12-02…2026-11-03 · дневные средние, минимумы и максимумы · глубина в см · температура в °C · пропуски не интерполируются</footer>
</body>
</html>
"""


def main():
    with DATA_PATH.open(encoding="utf-8") as stream:
        row_count = sum(1 for _ in stream) - 1
    if row_count != 17228:
        raise ValueError(f"expected 17228 data rows, got {row_count}")
    missing = [filename for _, filename in FIGURES if not (ROOT / "assets" / "figures" / filename).is_file()]
    if missing:
        raise FileNotFoundError(f"missing figures: {', '.join(missing)}")
    if not REPORT_PATH.is_file():
        raise FileNotFoundError(f"report PDF is missing: {REPORT_PATH.relative_to(ROOT)}")
    OUTPUT_PATH.write_text(build_page(), encoding="utf-8")
    print(f"data_file={DATA_PATH.relative_to(ROOT)}")
    print(f"figures={len(FIGURES)}")
    print(f"output={OUTPUT_PATH}")
    print(f"output_bytes={OUTPUT_PATH.stat().st_size}")


if __name__ == "__main__":
    main()
