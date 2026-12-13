# Sensor temperature visualization

Author: Лада Косова.

Заказчик: lada. Источник: Mattermost-тред `rc6t7iytktgd8fjwmpj48sc5fr`.

Задача — показать изменение температуры по датчикам, расположенным на разной
глубине, за год. Исходные данные — три выгрузки суточных `CSV.GZ`:
две серии `termocosa` и одна `termostatica_tc`. Каждая строка содержит время
измерения и значения температурных каналов. Конвертер собирает валидные записи
в tidy-таблицу дневных значений: `data/daily_temperature_means.csv`.

Колонки сопоставлены с глубинами: Тункинская долина — 0–300 см с шагом 30 см;
в Боргойской степи служебные `t0` исключены, а остальные каналы используют
заданные глубины цепочек. Дневной CSV содержит местоположение и `depth_cm`.

Дневной набор содержит 17 228 строк: Тункинская долина — 6 392, Боргойская
степь `termocosa` — 4 821, Боргойская степь `termostatica` — 6 015.

## Project outputs

- `data/daily_temperature_means.csv` — очищенный дневной набор: дата,
  место, серия, канал, глубина, число наблюдений, среднее, минимум и максимум;
- `assets/figures/` — 9 PNG: тепловые карты, линии по глубинам и амплитуды
  для трёх серий, плюс 3 сводных PDF;
- `assets/reports/sensor-temperature-appendix-20241202-20261103.pdf`
  — приложение к научной работе: титульная страница, аннотация, методика,
  характеристика серий и подписи всех девяти рисунков;
- `index.html` — галерея со всеми графиками и ссылками на скачивание
  приложения и CSV.

## Research environment

The pinned Nix flake provides Python, pandas, SciPy, Matplotlib, Pandoc,
Typst, and code-quality tools.

```bash
nix develop
make data
make check
make lint
```

The notebook template is `notebooks/analysis-template.ipynb`; citation
metadata is in `CITATION.cff`.

Intermediate heatmaps, depth-wise temperature lines, amplitude profiles, and
summary PDFs are generated with `make figures`. The scientific appendix HTML and
PDF are regenerated with `make report`; project agent rules and publication
requirements are in `AGENTS.md`.

The static gallery is generated with `make site` into `index.html`. It shows
all nine published PNG charts and one link to `data/daily_temperature_means.csv`.
Serve the repository with `python3 -m http.server 8000` and open
`http://localhost:8000/`. If the server is running one directory above the
project, open `http://localhost:8000/sensor-temperature-visualization/`.

## Automatic publication

After cloning, run `make setup-hooks` once. Every commit updates the local
`auto-publish` branch; the host watcher pushes that branch to GitHub, so
normal commits do not require a manual publish request.

Техническая документация конвейера, кода, библиотек и графиков:
`docs/project-technical-documentation.md`.
