import csv
import html
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "daily_temperature_means.csv"
OUTPUT_PATH = ROOT / "index.html"

FIGURE_GROUPS = [
    {
        "title": "Тункинская долина",
        "figures": [
            ("Температурная карта", "tunka-valley-temperature-heatmap-20241202-20261103.png"),
            ("График по глубинам", "tunka-valley-temperature-lines-20241202-20261103.png"),
            ("График амплитуд", "tunka-valley-temperature-amplitude-20241202-20261103.png"),
        ],
    },
    {
        "title": "Боргойская степь — termocosa",
        "figures": [
            ("Температурная карта", "borgoy-steppe-termocosa-temperature-heatmap-20250919-20261103.png"),
            ("График по глубинам", "borgoy-steppe-termocosa-temperature-lines-20250919-20261103.png"),
            ("График амплитуд", "borgoy-steppe-termocosa-temperature-amplitude-20250919-20261103.png"),
        ],
    },
    {
        "title": "Боргойская степь — termostatica",
        "figures": [
            ("Температурная карта", "borgoy-steppe-termostatica-temperature-heatmap-20250919-20261103.png"),
            ("График по глубинам", "borgoy-steppe-termostatica-temperature-lines-20250919-20261103.png"),
            ("График амплитуд", "borgoy-steppe-termostatica-temperature-amplitude-20250919-20261103.png"),
        ],
    },
]

REPORTS = [
    ("PDF: температурные карты", "temperature-heatmaps-intermediate.pdf"),
    ("PDF: графики по глубинам", "temperature-lines-intermediate.pdf"),
    ("PDF: графики амплитуд", "temperature-amplitude-intermediate.pdf"),
]


def escape(value):
    return html.escape(str(value), quote=True)


def source_summary():
    periods = {}
    with CSV_PATH.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            period = periods.setdefault(row["source"], [row["date"], row["date"], 0])
            period[0] = min(period[0], row["date"])
            period[1] = max(period[1], row["date"])
            period[2] += 1
    return "".join(
        f"<li><strong>{escape(source)}</strong> — {start}…{end}, "
        f"{count:,} строк</li>".replace(",", " ")
        for source, (start, end, count) in sorted(periods.items())
    )


def figure_sections():
    sections = []
    for group in FIGURE_GROUPS:
        cards = []
        for title, filename in group["figures"]:
            cards.append(
                '<figure class="figure-card">'
                f'<a href="assets/figures/{filename}" target="_blank" rel="noopener">'
                f'<img src="assets/figures/{filename}" alt="{escape(title)}" loading="lazy"></a>'
                f"<figcaption><strong>{escape(title)}</strong> — {escape(group['title'])}</figcaption>"
                "</figure>"
            )
        sections.append(
            f'<section class="figure-group"><h3>{escape(group["title"])}</h3>'
            f'<div class="figure-grid">{"".join(cards)}</div></section>'
        )
    return "".join(sections)


def report_section():
    links = "".join(
        f'<li><a href="assets/figures/{filename}" target="_blank" rel="noopener">{escape(title)}</a></li>'
        for title, filename in REPORTS
    )
    return f'<ul class="report-list">{links}</ul>'


def build_page():
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="author" content="Лада Косова">
  <title>Температура в грунте — данные и графики</title>
  <style>
    :root {{ color-scheme: light; --ink:#172331; --muted:#657286; --line:#d8deea; --panel:#fff; --background:#f3f6fb; --accent:#16697a; --accent-soft:#dff3f4; --shadow:0 10px 28px rgba(23,35,49,.08); }}
    * {{ box-sizing: border-box; }}
    body {{ margin:0; background:var(--background); color:var(--ink); font:15px/1.55 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; }}
    main,header,footer {{ width:min(1440px,calc(100% - 32px)); margin:0 auto; }}
    header {{ padding:30px 0 12px; }}
    .hero {{ background:linear-gradient(135deg,#fff,var(--accent-soft)); border:1px solid var(--line); border-radius:20px; padding:26px; box-shadow:var(--shadow); }}
    .eyebrow {{ display:block; text-transform:uppercase; letter-spacing:.12em; color:var(--accent); font-size:12px; font-weight:700; }}
    h1 {{ margin:8px 0 10px; font-size:clamp(28px,4vw,44px); line-height:1.1; }}
    .lead {{ max-width:900px; color:var(--muted); font-size:16px; }}
    .hero-links {{ display:flex; gap:10px; flex-wrap:wrap; margin-top:18px; }}
    .button {{ display:inline-block; border:1px solid transparent; border-radius:999px; padding:9px 16px; background:var(--accent); color:#fff; text-decoration:none; font-weight:650; }}
    .button.secondary {{ background:#fff; color:var(--accent); border-color:var(--accent); }}
    section {{ margin:22px 0; }}
    .panel {{ background:var(--panel); border:1px solid var(--line); border-radius:18px; padding:20px; box-shadow:var(--shadow); }}
    h2 {{ margin:0 0 16px; font-size:24px; }}
    h3 {{ margin:0 0 12px; font-size:18px; }}
    .metadata {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:12px; }}
    .metadata div {{ background:#f8fafc; border-radius:12px; padding:12px; min-height:72px; }}
    .label {{ display:block; color:var(--muted); font-size:12px; font-weight:650; }}
    .source-list,.report-list {{ margin:0; padding-left:20px; }}
    .controls {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px; margin-bottom:16px; }}
    label {{ display:grid; gap:5px; font-size:13px; font-weight:650; }}
    select,input {{ width:100%; border:1px solid var(--line); border-radius:10px; padding:9px 10px; font:inherit; background:#fff; }}
    .table-actions {{ display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-bottom:12px; }}
    .status {{ color:var(--muted); }}
    .table-wrap {{ overflow:auto; border:1px solid var(--line); border-radius:12px; }}
    table {{ width:100%; border-collapse:collapse; min-width:900px; }}
    th,td {{ padding:9px 11px; text-align:right; white-space:nowrap; }}
    th {{ position:sticky; top:0; background:#eaf1f5; cursor:pointer; user-select:none; }}
    th:first-child,td:first-child,th:nth-child(2),td:nth-child(2) {{ text-align:left; }}
    tbody tr:nth-child(even) {{ background:#f8fafc; }}
    .pager {{ display:flex; gap:8px; align-items:center; justify-content:flex-end; margin-top:12px; }}
    .pager button {{ border:1px solid var(--line); background:#fff; border-radius:8px; padding:6px 10px; cursor:pointer; }}
    .pager button:disabled {{ opacity:.45; cursor:not-allowed; }}
    .figure-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(320px,1fr)); gap:16px; }}
    .figure-card {{ margin:0; background:#fff; border:1px solid var(--line); border-radius:14px; overflow:hidden; box-shadow:var(--shadow); }}
    .figure-card img {{ display:block; width:100%; aspect-ratio:3/2; object-fit:contain; background:#fff; }}
    figcaption {{ padding:11px 13px; font-size:13px; }}
    .methodology {{ color:var(--muted); }}
    footer {{ padding:18px 0 36px; color:var(--muted); font-size:13px; }}
    @media(max-width:640px) {{ .hero,.panel {{ padding:17px; border-radius:14px; }} .table-actions {{ align-items:flex-start; flex-direction:column; }} }}
  </style>
</head>
<body>
<header>
  <div class="hero">
    <span class="eyebrow">Лада Косова · Sensor temperature visualization</span>
    <h1>Температура в грунте</h1>
    <p class="lead">Три датчиковые цепочки, дневные средние значения и все готовые графики: температурные карты, графики по глубинам и графики амплитуд.</p>
    <nav class="hero-links">
      <a class="button" href="#data">Данные</a>
      <a class="button secondary" href="#figures">Графики</a>
      <a class="button secondary" href="data/daily_temperature_means.csv" download>Скачать CSV</a>
    </nav>
  </div>
</header>
<main>
  <section id="sources" class="panel">
    <h2>Источники данных</h2>
    <ul class="source-list">{source_summary()}</ul>
    <p class="methodology">Страница показывает подготовленный дневной набор из исходных суточных <code>CSV.GZ</code>. Данные читаются из отдельного файла <code>{CSV_PATH.relative_to(ROOT)}</code>; конвейер и правила фильтрации описаны в документации проекта.</p>
  </section>
  <section id="data" class="panel">
    <h2>Данные: дневной CSV</h2>
    <div class="controls">
      <label>Место и серия<select id="source"></select></label>
      <label>Глубина, см<select id="depth"></select></label>
      <label>Дата с<input id="start" type="date"></label>
      <label>Дата по<input id="end" type="date"></label>
      <label>Показатель<select id="metric"><option value="temp_mean_c">Средняя, °C</option><option value="temp_min_c">Минимум, °C</option><option value="temp_max_c">Максимум, °C</option><option value="reading_count">Число замеров</option></select></label>
    </div>
    <div class="table-actions"><strong id="summary">Загрузка…</strong><button class="button secondary" id="download">Скачать выбранное CSV</button></div>
    <div class="table-wrap"><table><thead><tr>
      <th data-key="date">Дата</th><th data-key="location">Место</th><th data-key="source">Серия</th><th data-key="sensor_column">Датчик</th><th data-key="depth_cm">Глубина, см</th><th data-key="reading_count">Замеров</th><th data-key="temp_mean_c">Средняя, °C</th><th data-key="temp_min_c">Минимум, °C</th><th data-key="temp_max_c">Максимум, °C</th>
    </tr></thead><tbody id="table-body"></tbody></table></div>
    <div class="pager"><span id="page-status" class="status"></span><button id="previous">Назад</button><button id="next">Вперёд</button></div>
  </section>
  <section id="figures" class="panel">
    <h2>Температурные карты и графики</h2>
    {figure_sections()}
    <h3>Сводные отчёты</h3>{report_section()}
  </section>
  <section id="methodology" class="panel methodology">
    <h2>Методика</h2>
    <div class="metadata">
      <div><span class="label">Период</span>2024-12-02…2026-11-03</div>
      <div><span class="label">Агрегация</span>дневные count, mean, min и max</div>
      <div><span class="label">Глубина</span>сантиметры от поверхности</div>
      <div><span class="label">Температура</span>°C; амплитуды в K</div>
      <div><span class="label">Фильтр значений</span>−60…45 °C</div>
      <div><span class="label">Пропуски</span>не интерполируются</div>
    </div>
  </section>
</main>
<footer>Автор артефактов и метаданных: Лада Косова. Сбойная строка логгера termocosa_2024 за 2025-02-09 04:51 исключена целиком; служебные каналы t0 Боргойской степи не используются.</footer>
<script>
(() => {{
  let rows = [];
  let headers = [];
  const numericKeys = new Set(['depth_cm','reading_count','temp_mean_c','temp_min_c','temp_max_c']);
  const sourceSelect = document.getElementById('source');
  const depthSelect = document.getElementById('depth');
  const startInput = document.getElementById('start');
  const endInput = document.getElementById('end');
  const metricSelect = document.getElementById('metric');
  const summary = document.getElementById('summary');
  const tableBody = document.getElementById('table-body');
  const pageStatus = document.getElementById('page-status');
  const previousButton = document.getElementById('previous');
  const nextButton = document.getElementById('next');
  const pageSize = 100;
  let currentPage = 0, sortKey = 'date', sortDirection = 1;
  const initialize = csvText => {{
    const lines = csvText.trim().split('\\n');
    headers = lines[0].split(',');
    rows = lines.slice(1).map(line => {{
      const values = line.split(',');
      const row = {{}};
      headers.forEach((header, index) => {{ row[header] = numericKeys.has(header) ? Number(values[index]) : values[index]; }});
      return row;
    }});
    sourceSelect.innerHTML = [...new Set(rows.map(row => row.source))].sort().map(source => `<option value="${{source}}">${{source}}</option>`).join('');
    fillDepths();
    render();
  }};
  const bounds = source => {{
    const selected = rows.filter(row => row.source === source);
    return {{ depths:[...new Set(selected.map(row => row.depth_cm))].sort((a,b)=>a-b), start:selected[0].date, end:selected.at(-1).date }};
  }};
  const fillDepths = () => {{
    const info = bounds(sourceSelect.value);
    depthSelect.innerHTML = info.depths.map(depth => `<option value="${{depth}}">${{depth}} см</option>`).join('');
    startInput.min = info.start; startInput.max = info.end; endInput.min = info.start; endInput.max = info.end;
    startInput.value = info.start; endInput.value = info.end;
  }};
  const filteredRows = () => rows.filter(row => row.source === sourceSelect.value && row.depth_cm === Number(depthSelect.value) && row.date >= startInput.value && row.date <= endInput.value);
  const sortedRows = () => filteredRows().sort((left,right) => left[sortKey] < right[sortKey] ? -sortDirection : left[sortKey] > right[sortKey] ? sortDirection : 0);
  const render = () => {{
    const data = sortedRows();
    const pageCount = Math.max(1, Math.ceil(data.length / pageSize));
    currentPage = Math.min(currentPage, pageCount - 1);
    tableBody.innerHTML = data.slice(currentPage * pageSize,(currentPage + 1) * pageSize).map(row => `<tr><td>${{row.date}}</td><td>${{row.location}}</td><td>${{row.source}}</td><td>${{row.sensor_column}}</td><td>${{row.depth_cm}}</td><td>${{row.reading_count}}</td><td>${{row.temp_mean_c.toFixed(2)}}</td><td>${{row.temp_min_c.toFixed(2)}}</td><td>${{row.temp_max_c.toFixed(2)}}</td></tr>`).join('') || '<tr><td colspan="9" style="text-align:center">Нет строк</td></tr>';
    summary.textContent = `${{data.length}} строк · ${{startInput.value}}…${{endInput.value}}`;
    pageStatus.textContent = `Страница ${{currentPage + 1}} из ${{pageCount}}`;
    previousButton.disabled = currentPage === 0;
    nextButton.disabled = currentPage >= pageCount - 1;
  }};
  sourceSelect.addEventListener('change',() => {{ fillDepths(); currentPage=0; render(); }});
  [depthSelect,startInput,endInput,metricSelect].forEach(control => control.addEventListener('input',() => {{ currentPage=0; render(); }}));
  document.querySelectorAll('th').forEach(cell => cell.addEventListener('click',() => {{ sortDirection = cell.dataset.key === sortKey ? -sortDirection : 1; sortKey = cell.dataset.key; render(); }}));
  previousButton.addEventListener('click',() => {{ currentPage=Math.max(0,currentPage - 1); render(); }});
  nextButton.addEventListener('click',() => {{ currentPage += 1; render(); }});
  document.getElementById('download').addEventListener('click',() => {{
    const data = sortedRows();
    const csv = [headers.join(',')].concat(data.map(row => headers.map(header => row[header]).join(','))).join('\\n');
    const link = document.createElement('a');
    link.href = URL.createObjectURL(new Blob([csv],{{type:'text/csv;charset=utf-8'}}));
    link.download = 'sensor-temperature-selected.csv';
    link.click();
    URL.revokeObjectURL(link.href);
  }});
  fetch('{CSV_PATH.relative_to(ROOT)}').then(response => {{
    if (!response.ok) throw new Error(`status ${{response.status}}`);
    return response.text();
  }}).then(initialize).catch(error => {{
    summary.textContent = `Не удалось загрузить data/daily_temperature_means.csv: ${{error.message}}`;
    summary.style.color = '#b42318';
  }});
}})();
</script>
</body>
</html>
"""


def main():
    print(f"data_file={CSV_PATH.relative_to(ROOT)}")
    with CSV_PATH.open(encoding="utf-8") as stream:
        row_count = sum(1 for _ in stream) - 1
    OUTPUT_PATH.write_text(build_page(), encoding="utf-8")
    print(f"rows={row_count}")
    print(f"output={OUTPUT_PATH}")
    print(f"output_bytes={OUTPUT_PATH.stat().st_size}")


if __name__ == "__main__":
    main()
