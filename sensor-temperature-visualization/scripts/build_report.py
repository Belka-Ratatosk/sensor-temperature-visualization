import html
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "assets" / "reports"
HTML_PATH = OUTPUT_DIR / "sensor-temperature-appendix-20241202-20261103.html"
PDF_PATH = OUTPUT_DIR / "sensor-temperature-appendix-20241202-20261103.pdf"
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


def contents_items():
    items = []
    for item in FIGURES:
        label = f"А.{item['number']}"
        items.append(f"<li><strong>Рисунок {label}.</strong> {escape(item['title'])}</li>")
    return "".join(items)


def figure_sections():
    sections = []
    for item in FIGURES:
        label = f"А.{item['number']}"
        sections.append(
            '<section class="figure-page">'
            '<div class="page-context">Приложение А · Температурный профиль грунта</div>'
            f'<h2>Рисунок {label}. {escape(item["title"])}</h2>'
            f'<img src="../figures/{item["file"]}" alt="{escape(item["title"])}">'
            f'<figcaption><strong>Рисунок {label}.</strong> {escape(item["caption"])}</figcaption>'
            "</section>"
        )
    return "".join(sections)


def build_html():
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <title>Приложение А. Температурный профиль грунта</title>
  <style>
    @page {{ size: A4; margin: 22mm 20mm 20mm; }}
    html {{ print-color-adjust: exact; }}
    body {{ margin: 0; color: #17212b; font: 10.5pt/1.48 "Times New Roman", "Liberation Serif", serif; }}
    .appendix-title {{ height: 210mm; display: grid; align-content: center; justify-items: center; text-align: center; break-after: page; }}
    .kind {{ text-transform: uppercase; letter-spacing: .18em; font-size: 8.5pt; color: #506174; }}
    h1 {{ max-width: 158mm; margin: 4mm 0 5mm; font-size: 20pt; line-height: 1.22; }}
    .subtitle {{ max-width: 156mm; margin: 0; font-size: 11.5pt; color: #334150; }}
    .title-meta {{ margin-top: 8mm; font-size: 9.5pt; line-height: 1.5; color: #334150; }}
    h2 {{ margin: 6mm 0 3mm; font-size: 13pt; line-height: 1.25; }}
    h3 {{ margin: 5mm 0 2mm; font-size: 10.5pt; }}
    p, li {{ text-align: justify; hyphens: auto; }}
    p {{ margin: 0 0 2.5mm; }}
    section {{ break-inside: avoid; }}
    .data-page {{ break-before: page; }}
    .page-context {{ height: 5mm; margin-bottom: 3mm; border-bottom: .3pt solid #96a1ad; font-size: 7.5pt; letter-spacing: .12em; text-transform: uppercase; color: #657380; }}
    .figure-page {{ break-before: page; padding-top: 0; }}
    .figure-page img {{ display: block; width: 100%; max-height: 196mm; object-fit: contain; border: .2pt solid #d6dbe2; }}
    figcaption {{ margin-top: 4mm; font-size: 9.5pt; line-height: 1.38; text-align: justify; }}
    .method-list {{ margin: 0; padding-left: 5mm; }}
    .method-list li {{ margin-bottom: 1.5mm; }}
    .series-table {{ width: 100%; border-collapse: collapse; margin-top: 2mm; font-size: 8.6pt; line-height: 1.35; }}
    .series-table caption {{ caption-side: top; padding-bottom: 1.5mm; text-align: left; font-size: 9pt; }}
    .series-table th, .series-table td {{ border: .2pt solid #96a1ad; padding: 2mm; vertical-align: top; text-align: left; }}
    .series-table th {{ background: #f3f5f7; font-weight: 700; }}
    .contents {{ margin: 2mm 0 0; padding: 0; list-style: none; columns: 2; column-gap: 9mm; font-size: 8.9pt; }}
    .contents li {{ margin-bottom: 1.5mm; break-inside: avoid; text-align: left; }}
    .data-line {{ margin-top: 6mm; padding-top: 3mm; border-top: .3pt solid #96a1ad; font-size: 9pt; }}
  </style>
</head>
<body>
  <section class="appendix-title">
    <div class="kind">Приложение А</div>
    <h1>Визуализация температурного профиля грунта на разной глубине</h1>
    <p class="subtitle">Тункинская долина и Боргойская степь; периоды наблюдений 02.12.2024—03.11.2026 и 19.09.2025—03.11.2026</p>
    <div class="title-meta">
      Дополнение к научной работе · Автор и ответственность за метаданные: Лада Косова<br>
      Дата составления: 13 декабря 2026 г. · Дневное агрегирование, без интерполяции
    </div>
  </section>

  <section>
    <h2>Назначение приложения</h2>
    <p>Приложение содержит полный иллюстративный блок к научной работе. Для каждой из трёх заглублённых датчиковых цепочек приведены температурная карта «дата—глубина», временные линии по глубинам и вертикальный профиль температурных амплитуд. Материалы позволяют сопоставить сезонный ход температуры и его затухание с глубиной.</p>

    <h2>Материалы и методы</h2>
    <ul class="method-list">
      <li>Использованы три серии логгеров: <strong>termocosa_2024</strong> (Тункинская долина), <strong>termocosa_2025</strong> и <strong>termostatica_tc</strong> (Боргойская степь).</li>
      <li>Глубины приведены в сантиметрах от поверхности. Служебные каналы t0 в Боргойской степи исключены.</li>
      <li>Значения вне диапазона −60…45 °C отбракованы. Сбойная строка логгера termocosa_2024 за 2025-02-09 04:51:00 удалена целиком.</li>
      <li>Для каждых даты, серии и глубины рассчитаны число наблюдений, среднее, минимум и максимум.</li>
      <li>Пропуски не интерполировались. Температура на картах и линиях указана в °C; амплитуда — в K.</li>
    </ul>

  </section>

  <section class="data-page">
    <h2>Характеристика серий</h2>
    <table class="series-table">
      <caption>Таблица А.1. Наблюдательные серии и дневной массив данных</caption>
      <thead><tr><th>Серия</th><th>Место</th><th>Период</th><th>Глубины</th><th>Строк</th></tr></thead>
      <tbody>
        <tr><td>termocosa_2024</td><td>Тункинская долина</td><td>02.12.2024—03.11.2026</td><td>0—300 см, шаг 30 см</td><td>6 392</td></tr>
        <tr><td>termocosa_2025</td><td>Боргойская степь</td><td>19.09.2025—03.11.2026</td><td>3—278 см, заданная цепочка</td><td>4 821</td></tr>
        <tr><td>termostatica_tc</td><td>Боргойская степь</td><td>19.09.2025—03.11.2026</td><td>1—279 см, заданная цепочка</td><td>6 015</td></tr>
      </tbody>
    </table>

    <h2>Содержание иллюстраций</h2>
    <ol class="contents">
      {contents_items()}
    </ol>

    <h3>Доступность и воспроизводимость</h3>
    <p>Исходный дневной набор содержит 17 228 строк. Файл <code>data/daily_temperature_means.csv</code> содержит дату, место, серию, канал, глубину, число наблюдений, среднее, минимум и максимум температуры.</p>
    <p class="data-line">Графики воспроизводятся командой <code>make figures</code>; настоящее приложение — командой <code>make report</code>.</p>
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
