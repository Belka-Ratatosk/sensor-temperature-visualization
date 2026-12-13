import html
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "assets" / "reports"
HTML_PATH = OUTPUT_DIR / "sensor-temperature-scientific-report-20241202-20261103.html"
PDF_PATH = OUTPUT_DIR / "sensor-temperature-scientific-report-20241202-20261103.pdf"
DATA_PATH = ROOT / "data" / "daily_temperature_means.csv"

FIGURES = [
    {
        "number": 1,
        "title": "Тункинская долина: температурная карта",
        "file": "tunka-valley-temperature-heatmap-20241202-20261103.png",
        "caption": "Дневные средние температуры по дате и глубине. Светлые ячейки означают отсутствие валидных наблюдений. Глубина указана в сантиметрах, температура — в градусах Цельсия.",
    },
    {
        "number": 2,
        "title": "Тункинская долина: температура по глубинам",
        "file": "tunka-valley-temperature-lines-20241202-20261103.png",
        "caption": "Дневные средние значения температуры; каждая линия соответствует одному датчику. Разрывы линий показывают дни без наблюдений, данные не интерполированы.",
    },
    {
        "number": 3,
        "title": "Тункинская долина: амплитуды температуры",
        "file": "tunka-valley-temperature-amplitude-20241202-20261103.png",
        "caption": "Разность между максимумом и минимумом температуры за весь период наблюдений. По оси глубин — сантиметры, по оси амплитуд — кельвины.",
    },
    {
        "number": 4,
        "title": "Боргойская степь, termocosa: температурная карта",
        "file": "borgoy-steppe-termocosa-temperature-heatmap-20250919-20261103.png",
        "caption": "Дневные средние температуры для серии termocosa. Служебный канал t0 исключён; глубины заданы цепочкой датчиков.",
    },
    {
        "number": 5,
        "title": "Боргойская степь, termocosa: температура по глубинам",
        "file": "borgoy-steppe-termocosa-temperature-lines-20250919-20261103.png",
        "caption": "Дневные средние значения для каждой глубины серии termocosa. Пустые точки соответствуют отсутствию валидных наблюдений.",
    },
    {
        "number": 6,
        "title": "Боргойская степь, termocosa: амплитуды температуры",
        "file": "borgoy-steppe-termocosa-temperature-amplitude-20250919-20261103.png",
        "caption": "Профиль амплитуд после исключения значений вне физического диапазона −60…45 °C.",
    },
    {
        "number": 7,
        "title": "Боргойская степь, termostatica: температурная карта",
        "file": "borgoy-steppe-termostatica-temperature-heatmap-20250919-20261103.png",
        "caption": "Дневные средние температуры для серии termostatica. Служебный канал t0 не используется.",
    },
    {
        "number": 8,
        "title": "Боргойская степь, termostatica: температура по глубинам",
        "file": "borgoy-steppe-termostatica-temperature-lines-20250919-20261103.png",
        "caption": "Изменение дневных средних температур на каждой глубине серии termostatica.",
    },
    {
        "number": 9,
        "title": "Боргойская степь, termostatica: амплитуды температуры",
        "file": "borgoy-steppe-termostatica-temperature-amplitude-20250919-20261103.png",
        "caption": "Профиль температурных амплитуд для серии termostatica. Разность температур численно одинакова в °C и K.",
    },
]


def escape(value):
    return html.escape(str(value), quote=True)


def figure_sections():
    sections = []
    for item in FIGURES:
        sections.append(
            '<section class="figure-page">'
            f'<h2>Рисунок {item["number"]}. {escape(item["title"])}</h2>'
            f'<img src="../figures/{item["file"]}" alt="{escape(item["title"])}">'
            f'<figcaption><strong>Рисунок {item["number"]}.</strong> {escape(item["caption"])}</figcaption>'
            "</section>"
        )
    return "".join(sections)


def build_html():
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <title>Температурный профиль грунта: научный отчёт</title>
  <style>
    @page {{ size: A4; margin: 20mm 18mm 18mm; }}
    html {{ print-color-adjust: exact; }}
    body {{ margin: 0; color: #17212b; font: 10.5pt/1.48 "Times New Roman", "Liberation Serif", serif; }}
    .cover {{ height: 245mm; display: grid; align-content: center; justify-items: center; text-align: center; }}
    .kind {{ text-transform: uppercase; letter-spacing: .16em; font-size: 9pt; color: #506174; }}
    h1 {{ max-width: 165mm; margin: 14mm 0 6mm; font-size: 22pt; line-height: 1.25; }}
    .subtitle {{ max-width: 150mm; margin: 0; font-size: 13pt; }}
    .cover-meta {{ margin-top: 20mm; font-size: 11pt; }}
    h2 {{ margin: 0 0 5mm; font-size: 14pt; line-height: 1.25; }}
    h3 {{ margin: 6mm 0 2mm; font-size: 11.5pt; }}
    p {{ margin: 0 0 3mm; text-align: justify; hyphens: auto; }}
    section {{ break-inside: avoid; }}
    .figure-page {{ break-before: page; padding-top: 2mm; }}
    .figure-page img {{ display: block; width: 100%; max-height: 196mm; object-fit: contain; border: .2pt solid #d6dbe2; }}
    figcaption {{ margin-top: 4mm; font-size: 9.5pt; line-height: 1.38; text-align: justify; }}
    .method-list {{ margin: 0; padding-left: 5mm; }}
    .method-list li {{ margin-bottom: 1.5mm; }}
    .data-line {{ margin-top: 8mm; font-size: 9.5pt; }}
  </style>
</head>
<body>
  <section class="cover">
    <div class="kind">Научно-аналитический отчёт</div>
    <h1>Температурный профиль грунта на разной глубине</h1>
    <p class="subtitle">Тункинская долина и Боргойская степь, 02.12.2024—03.11.2026</p>
    <div class="cover-meta">
      Автор и ответственность за метаданные: Лада Косова<br>
      Дата отчёта: 13 декабря 2026 г.<br>
      Визуализация: 9 рисунков
    </div>
  </section>

  <section>
    <h2>Аннотация</h2>
    <p>Отчёт представляет температурные наблюдения трёх заглублённых датчиковых цепочек. Для каждой серии построены температурная карта «дата—глубина», временные линии по глубинам и профиль амплитуд. Материалы позволяют оценить сезонный ход температуры и его затухание с глубиной.</p>
    <p>Показания агрегированы в дневные значения без заполнения пропусков. Сбойные и физически неправдоподобные значения исключены; пустые области обозначают отсутствие валидных наблюдений.</p>

    <h2>Материалы и методы</h2>
    <ul class="method-list">
      <li>Использованы три серии логгеров: <strong>termocosa_2024</strong> (Тункинская долина), <strong>termocosa_2025</strong> и <strong>termostatica_tc</strong> (Боргойская степь).</li>
      <li>Глубины приведены в сантиметрах от поверхности. Служебные каналы t0 в Боргойской степи исключены.</li>
      <li>Значения вне диапазона −60…45 °C отбракованы. Сбойная строка логгера termocosa_2024 за 2025-02-09 04:51:00 удалена целиком.</li>
      <li>Для каждых даты, серии и глубины рассчитаны число наблюдений, среднее, минимум и максимум.</li>
      <li>Пропуски не интерполировались. Температура на картах и линиях указана в °C; амплитуда — в K.</li>
    </ul>

    <h3>Доступность данных</h3>
    <p>Исходный дневной набор содержит 17 228 строк: Тункинская долина — 6 392, серия termocosa — 4 821, серия termostatica — 6 015. Файл <code>data/daily_temperature_means.csv</code> содержит дату, место, серию, канал, глубину, число наблюдений и статистики температуры.</p>
    <p class="data-line">Рисунки 1—9 воспроизводятся из дневного набора командой <code>make figures</code>; настоящий отчёт — командой <code>make report</code>.</p>
  </section>
  {figure_sections()}
</body>
</html>
"""


def chromium_executable():
    import os

    return os.environ.get("CHROMIUM", "chromium")


def main():
    missing = [item["file"] for item in FIGURES if not (ROOT / "assets" / "figures" / item["file"]).is_file()]
    if missing:
        raise FileNotFoundError(f"missing figures: {', '.join(missing)}")
    if not DATA_PATH.is_file():
        raise FileNotFoundError(DATA_PATH)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    HTML_PATH.write_text(build_html(), encoding="utf-8")
    command = [
        chromium_executable(),
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--disable-dev-shm-usage",
        "--js-flags=--jitless",
        "--print-to-pdf-no-header",
        f"--print-to-pdf={PDF_PATH}",
        HTML_PATH.as_uri(),
    ]
    result = subprocess.run(command, cwd=ROOT, check=False)
    if result.returncode:
        raise RuntimeError(f"Chromium exited with code {result.returncode}")
    if not PDF_PATH.is_file() or PDF_PATH.stat().st_size < 1000:
        raise RuntimeError("PDF was not created")
    print(f"html={HTML_PATH.relative_to(ROOT)}")
    print(f"pdf={PDF_PATH.relative_to(ROOT)}")
    print(f"figures={len(FIGURES)}")
    print(f"pdf_bytes={PDF_PATH.stat().st_size}")


if __name__ == "__main__":
    main()
