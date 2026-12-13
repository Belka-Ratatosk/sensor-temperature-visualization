# Source code snapshot

Project: `sensor-temperature-visualization`.
Branch: `feat/sensor-temperature-visualization`.
Source commit: `156d480`.
Generated: 2026-12-13 01:25 UTC.
Author: Лада Косова.

This snapshot contains source code, configuration, documentation, and
reproducibility files. It does not contain binary figures, generated
reports, source archives, or the large tidy CSV. Rebuild data with
`make data`, audit it with `make audit`, and rebuild figures with
`make figures` inside `nix develop`.

## Files

### `.envrc`

```````text
use flake

```````

### `.gitignore`

```````text
assets/raw/
assets/*.zip
__pycache__/
.ipynb_checkpoints/
.ruff_cache/
.venv/
.pytest_cache/
.quarto/
.nix-dev-shell

```````

### `AGENTS.md`

```````markdown
# Project agent rules

Author for all scientific artifacts and metadata: Лада Косова.

1. Work only in `feat/sensor-temperature-visualization` or a focused fix branch
   for this project. Commit in small meaningful steps; never push history.
2. After every substantive data, statistics, or visualization change, create an
   intermediate artifact in `assets/figures/`. Use PNG or SVG for quick review,
   PDF for reports, and MP4/WebM only for temporal animations.
3. Artifact file names must use ASCII, hyphens, and no spaces. Include the
   place, measurement, date range, and output type when practical.
4. Every visualization must state its source period, depth units, temperature
   units, aggregation interval, and missing-data treatment. Blank cells mean no
   valid observations for that day and sensor.
5. Before finishing a substantive change, publish at least one new artifact to
   the original Mattermost thread with `mm post --thread <post_id> --file
   <artifact>`, then update `STATUS.md` and commit the artifact.
6. Keep reproducibility: if an artifact cannot be regenerated from a committed
   command, it is not a project deliverable.
7. Never publish secrets, credentials, private identifiers, or attachments
   that were not explicitly provided for this project.

```````

### `CITATION.cff`

```````yaml
cff-version: 1.2.0
message: "Please cite this research toolkit when reusing its data pipeline or visualizations."
title: "Sensor Temperature Visualization"
version: "0.1.0"
date-released: "2026-12-12"
authors:
  - family-names: Косова
    given-names: Лада
license: "LicenseRef-All-Rights-Reserved"

```````

### `Makefile`

```````makefile
# Author: Лада Косова
PYTHON := python

.PHONY: data audit figures format lint check publish

data:
	$(PYTHON) scripts/build_daily_csv.py

audit:
	$(PYTHON) scripts/audit_data_quality.py

figures:
	$(PYTHON) scripts/make_intermediate_figures.py

format:
	black scripts

lint:
	ruff check scripts
	$(PYTHON) -m compileall -q scripts

check: lint

publish:
	test -n "$(FILE)"
	mm post --thread $${MM_THREAD_ID:?Set MM_THREAD_ID} --file "$(FILE)"

```````

### `PLAN.md`

```````markdown
# Plan

Author: Лада Косова.

1. Разобрать формат и валидность выгрузок — готово.
2. Нормализовать данные в дневной tidy-CSV — готово.
3. Уточнить маппинг каналов на глубины и названия трёх мест — ожидает данных.
4. Согласовать вид графика: годовая матрица, линии/фасеты или интерактив.
5. Собрать выбранный график и проверить его на диапазонах и пропусках.
6. Воспроизводимая научная среда и оформление — готово.
7. Промежуточные визуализации и правила публикации — готово.
8. Согласовать финальный вид графика и собрать научный отчёт.

```````

### `README.md`

```````markdown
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
summary PDFs are generated with `make figures`; project agent rules and
publication requirements are in `AGENTS.md`.

Техническая документация конвейера, кода, библиотек и графиков:
`docs/project-technical-documentation.md`.

```````

### `STATUS.md`

```````markdown
# Status

Author: Лада Косова.

Готово: дневной tidy-CSV приведён к местоположениям и глубинам. Служебные `t0`
в Боргойской степи исключены. Осталось согласовать вид финального графика:
тепловая матрица или интерактивная страница.
Следующий шаг: собрать выбранный график и проверить его на пропусках.
Настроена reproducible-среда Nix: анализ, визуализация, Pandoc, Typst
и проверки качества кода. Автор указан в проекте и шаблоне.
Промежуточные графики сохраняются в `assets/figures` и публикуются в треде.
Настроены правила: после значимого изменения данных или графика создаётся
артефакт PNG/PDF/видео, публикуется в этом треде и фиксируется в git.
Собраны три PNG-тепловые матрицы и сводный PDF; превью и PDF опубликованы.
Собраны три PNG-линейных графика и сводный PDF: по оси X дата, по оси Y
температура, одна линия — одна глубина.
Собраны три PNG-профиля амплитуд и сводный PDF: по оси X глубина, по оси Y
разность между максимумом и минимумом температуры за период в кельвинах.
Добавлен физический фильтр −60…45 °C: он исключил 30 служебных ошибок
датчиков (значения −100, −273,15 и +327,67 °C), после чего амплитуды стали
физически интерпретируемыми. Конвертер теперь пишет CSV с переносами строк LF.
Добавлен фильтр сбойной строки логгера `termocosa_2024` за
2025-02-09 04:51:00: строка исключена целиком, потому что одновременно
исказились несколько каналов и начался пропуск данных. Исправленные амплитуды
собраны и опубликованы; на 240 см амплитуда снижена с 45,3 до 7,4 K.
Проведена проверка качества дневного набора: схема, глубины, средние значения
и отсутствие дублей подтверждены. Точные пропуски измерены, интерполяция
не выполнялась. Главные разрывы: 82 пустых дня в Тункинской долине,
9 дней в серии termocosa и 10 дней в серии termostatica; на глубине 0 см
в Тункинской долине нет данных с 20.06.2025 по 03.11.2026.
Добавлен повторяемый аудит качества и отчёт с рекомендацией: пропуски оставлять
видимыми, заполнять только короткие разрывы и помечать восстановленные точки.
Добавлена техническая документация: входной формат, преобразование данных,
схема дневного CSV, построение тепловой карты и линий, код, библиотеки,
Nix-среда и ограничения.

```````

### `assets/figures/.gitkeep`

```````text


```````

### `assets/figures/README.md`

```````markdown
# Intermediate figures

Author: Лада Косова.

The PNG files show daily mean temperature by date and sensor depth for each
location. The PDF contains the same three views for report review. Blank cells
mean no valid observations for that day and sensor. Regenerate every artifact
from the tidy dataset with `make figures`.

```````

### `docs/project-technical-documentation.md`

```````markdown
# Техническая документация проекта

Автор: Лада Косова. Дата: 2026-12-12.
Проект: Sensor Temperature Visualization, версия 0.1.0.
Задача: показать изменение температуры датчиков на разных глубинах.

## Коротко о проекте

Проект превращает суточные архивы датчиков в одну аккуратную таблицу и строит
из неё научные графики. Основной язык проекта — Python 3.11. Оболочка и список
зависимостей описаны на языке Nix, повторяемые команды — в `Makefile`.
Для обработки данных и графиков используется pandas и Matplotlib; конвертер
и аудит качества написаны на стандартной библиотеке Python без внешних пакетов.

Входные данные — три набора сжатых CSV-файлов:

| Серия | Место | Период | Рабочие глубины, см |
|---|---|---|---|
| `termocosa_2024` | Тункинская долина | 2024-12-02…2026-11-03 | 0, 30, …, 300 |
| `termocosa_2025` | Боргойская степь (termocosa) | 2025-09-19…2026-11-03 | 3, 28, …, 278 |
| `termostatica_tc` | Боргойская степь (termostatica) | 2025-09-19…2026-11-03 | 1, 19, …, 279 |

Для обеих серий Borgoy канал `t0` считается служебным и исключается.
Итоговый дневной набор содержит 17 228 строк: 6 392 для Тункинской долины,
4 821 для `termocosa_2025` и 6 015 для `termostatica_tc`.

## Структура проекта

```text
data/daily_temperature_means.csv       основная tidy-таблица
scripts/build_daily_csv.py             конвертер исходных файлов
scripts/make_intermediate_figures.py   тепловые карты и линейные графики
scripts/audit_data_quality.py          аудит пропусков и схемы
assets/raw/                            распакованные исходные CSV.GZ
assets/figures/                        PNG и сводные PDF
assets/reports/                        отчёты и машинный аудит
styles/scientific.mplstyle             общий научный стиль графиков
flake.nix, flake.lock                  воспроизводимая среда Nix
Makefile                               команды проекта
```

Каталог `assets/raw/` локальный и не отслеживается git: исходные архивы
приходят вложениями. Конвертер ожидает, что архивы распакованы в подкаталоги
`assets/raw/` и сохраняют имена файлов `*.csv.gz`.

## Как запустить

```bash
cd /projects/Creativ/sensor-temperature-visualization
nix develop
make data      # пересобрать дневной CSV из assets/raw
make figures   # пересобрать тепловые карты и линии
make audit     # пересчитать пропуски и проверки качества
make lint      # проверки ruff и компиляции Python
```

Готовые графики можно открыть без пересборки в `assets/figures/`.
PNG удобны для быстрого просмотра, сводные PDF собраны для показа и печати.

## Входной формат

Каждый исходный файл — сжатый текстовый CSV. Первая колонка — `datetime`
в формате ISO 8601, например `2025-09-20T00:01:00`. Дальше идут температурные
каналы `t0`, `t1`, … или `t_0`, `t_1`, …. Одна строка соответствует одному
моменту измерения.

Пустое значение, нечисловое значение, `NaN`, `inf` или `-inf` отбрасывается.
Также отбрасываются значения вне физического диапазона от −60 до +45 °C.
Диапазон выбран заведомо шире сезонных температур почвы, но он отсекает
служебные ошибки датчиков. Всего после проверки диапазона исключено 30 значений:
11 в Тункинской долине, 4 в серии `termocosa` и 15 в серии `termostatica`.
Отдельно исключена одна строка логгера `termocosa_2024` за
2025-02-09 04:51:00. В ней одновременно исказились несколько каналов, например
канал 240 см показал −38 °C вместо примерно +2,4 °C минутой ранее. Строка была
последней перед пропуском данных, поэтому отбрасывается целиком как сбой записи.
Файлы с неправильным временем тоже отбрасываются построчно: ошибка в одной
строке не отменяет валидные строки того же файла. Некоторые файлы Borgoy не
имеют строки заголовка. Конвертер распознаёт их по корректной дате в первой
колонке и восстанавливает номера каналов по позиции. Это важно, потому что
полное удаление таких файлов создало бы ложные пропуски.

## Как преобразуются данные

Конвертер `scripts/build_daily_csv.py` работает в семь шагов.

1. Находит в `assets/raw/` три каталога и сопоставляет имя каталога с серией:
   `termocosa_2024`, `termocosa_2025` или `termostatica_tc`.
2. Сопоставляет серию с местом: Тункинская долина или одна из двух серий
   Боргойской степи.
3. Открывает каждый `.csv.gz` как текст в UTF-8 с поддержкой BOM. Замена
   повреждённых символов нужна, чтобы одна служебная ошибка не остановила
   весь набор.
4. Читает CSV построчно и разбирает время через `datetime.fromisoformat`.
   Дата отбрасывается до дня: все валидные измерения одних суток попадают
   в одну группу.
5. Разбирает температуру как число с плавающей точкой. Нечисловые, бесконечные
   и физически неправдоподобные значения становятся пустыми и не участвуют
   в расчёте.
6. Сопоставляет номер канала с физической глубиной. Для Тункинской долины
   индексы `0…10` превращаются в `0…300 см` с шагом 30 см. Для Borgoy индекс 0
   пропускается, остальные каналы получают заданные цепочки глубин.
7. Для каждой тройки «дата + серия + глубина» считает число валидных измерений,
   среднее, минимум и максимум.

Результат записывается в `data/daily_temperature_means.csv`:

| Колонка | Смысл |
|---|---|
| `date` | локальная календарная дата измерения |
| `location` | название места |
| `source` | техническое имя исходной серии |
| `sensor_column` | исходный канал, например `t3` |
| `depth_cm` | физическая глубина в сантиметрах |
| `reading_count` | сколько валидных измерений попало в сутки |
| `temp_mean_c` | среднесуточная температура, °C |
| `temp_min_c` | минимальная температура за сутки, °C |
| `temp_max_c` | максимальная температура за сутки, °C |

Строки отсортированы по дате и серии. Значения агрегатов округляются до четырёх
знаков после запятой. Никакой интерполяции при этом нет: если валидных измерений
за день нет, строки в таблице просто не будет. Именно поэтому пустая клетка
на графике означает «нет наблюдения», а не ноль.

Пример чтения строки: `2024-12-02`, `t1`, `depth_cm=30`,
`reading_count=897`, `temp_mean_c=-2.0976` означает, что в этот день датчик
на 30 см дал 897 валидных значений, а их среднее равно −2,0976 °C.

## Как строятся графики

Скрипт `scripts/make_intermediate_figures.py` читает дневной CSV через
`pandas.read_csv(..., parse_dates=["date"])`. Для каждого места он создаёт
широкую матрицу командой `pivot`: строки — даты, колонки — глубины, значения —
`temp_mean_c`.

### Тепловая карта

Matplotlib рисует матрицу функцией `pcolormesh`. Ось X — время, ось Y — глубина,
ось инвертируется, чтобы ноль сантиметров был сверху. Цвет — температура,
палитра `RdYlBu_r`: синий холоднее, красный теплее. Границы цветовой шкалы
задаются отдельно для каждого места по фактическому минимуму и максимуму,
поэтому места не сравниваются по цвету впрямую, но каждый график использует
весь диапазон читаемо. Пропущенные значения остаются пустыми.

### Линейный график

Для каждой глубины создаётся отдельная линия. Ось X — дата, ось Y — температура.
Цвета берутся из палитры `turbo`, поэтому соседние глубины имеют близкие, но
различимые цвета. Легенда справа показывает соответствие цвета и глубины.
Пропущенные дневные значения не заполняются, поэтому линия обрывается на
настоящем пропуске.

На обеих версиях график подписывает период, единицы, агрегацию и обработку
пропусков. Метки оси X ставятся раз в два месяца. Файлы сохраняются в PNG
с разрешением 300 DPI и в многостраничный PDF через `PdfPages`. В метаданные
записывается автор Лада Косова.

Имена файлов содержат место, тип графика и период, например:
`tunka-valley-temperature-lines-20241202-20261103.png`.

### Амплитуда по глубинам

Третий тип графика отвечает на вопрос: насколько сильно менялась температура
на одной глубине за весь период наблюдений. Для каждой глубины скрипт берёт
максимум всех дневных максимумов и вычитает минимум всех дневных минимумов.
По оси X отложена глубина, по оси Y — амплитуда в кельвинах.

Разность температур численно одинакова в градусах Цельсия и в кельвинах:
изменение на 20 °C — это изменение на 20 K. На графике подписаны значения,
а нижняя сноска объясняет период, источники и фильтр валидных наблюдений.
Сводный файл называется `temperature-amplitude-intermediate.pdf`.
После исключения сбойной строки амплитуда на глубине 240 см в Тункинской долине
снижается с 45,3 до 7,4 K; амплитуда на 180 см снижается с 16,4 до 11,9 K.

## Код и его реализация

`build_daily_csv.py` намеренно не требует pandas. Он использует `csv` для
парсинга строк, `gzip` для сжатых файлов, `datetime` для времени, `math`
для проверки конечности числа, `pathlib` для путей и `defaultdict` для
группировки. Это делает первичную обработку простой и понятной.

`make_intermediate_figures.py` использует `pandas` для чтения, разворота
таблицы и группировки, а рисование — `matplotlib.pyplot`, `matplotlib.dates`
и `matplotlib.backends.backend_pdf.PdfPages`. Такой раздел уменьшает вероятность
скрытых преобразований данных: агрегация уже зафиксирована в CSV, график только
меняет форму таблицы или сводит её по глубинам.

`audit_data_quality.py` проверяет ожидаемые места и глубины, дубли ключей,
корректность `min ≤ mean ≤ max`, физический диапазон температур, календарные
пропуски, разрывы по каждой глубине, суточное число наблюдений и исходные
файлы. Он тоже работает на стандартной библиотеке и сохраняет подробный
результат в JSON.

## Научная среда

Nix-оболочка собирает Python 3.11 с numpy, pandas, scipy, matplotlib и pytest.
Дополнительно доступны black, ruff, GNU Make, Pandoc, Typst, jq и ShellCheck.
Точная версия набора зафиксирована в `flake.lock`, поэтому повторное открытие
среды даёт тот же набор программ.

При входе в `nix develop` оболочка автоматически:

- указывает Matplotlib стиль `styles/scientific.mplstyle`;
- добавляет `scripts/` в `PYTHONPATH`;
- выбирает невидимый бэкенд `Agg`, чтобы графики собирались без окна;
- печатает напоминание об авторе проекта.

Стиль задаёт белый фон, сетку, размеры шрифтов, отсутствие верхней и правой
рамки, 300 DPI и плотное сохранение рисунка.

## Проверки и ограничения

Проверено: места и глубины соответствуют заданным цепочкам; дублей
«дата + серия + глубина» нет; минимум не превышает среднее, а среднее не
превышает максимум. Полный отчёт о пропусках —
`assets/reports/data-validation-20261212.md`.

Главные ограничения:

- календарная дата берётся из строк времени без смены часового пояса;
- значения вне диапазона −60…45 °C считаются ошибками датчика и не участвуют
  в амплитудах;
- пропуски не заполняются и не интерполируются;
- серии Borgoy не объединяются, потому что это разные приборные серии;
- тепловые карты и линии показывают дневные средние, а не мгновенные значения;
- одна распознанная сбойная строка логгера исключается целиком, а не только
  самое выдающееся значение;
- если исходные архивы отсутствуют в локальном `assets/raw/`, сначала нужно
  распаковать их в ожидаемую структуру.

## Как цитировать

Метаданные цитирования находятся в `CITATION.cff`. Название —
Sensor Temperature Visualization, версия 0.1.0, автор — Лада Косова.

```````

### `docs/research-workflow.md`

```````markdown
# Research workflow

Author: Лада Косова.

## Working environment

1. Enter the environment with `nix develop`.
2. Prepare the tidy dataset with `make data`.
3. Explore and plot with Python or the notebook template.
4. Check code with `make lint`; format it with `make format`.

The Nix lockfile pins the package set. Report figures use
`styles/scientific.mplstyle`, which is loaded automatically in the shell.

Intermediate review artifacts are required after substantive data or
visualization changes. Generate them with `make figures`, place outputs in
`assets/figures/`, publish at least one to the original Mattermost thread,
and commit the regenerated files. `make publish FILE=<artifact>` sends one
file when `MM_THREAD_ID` is set.

## Scientific-output conventions

- Save processed tables as UTF-8 CSV files in `data/`.
- Save publication figures in `assets/figures/` at 300 DPI.
- Use ASCII file names without spaces; keep human-readable titles in plots.
- Name figures by place, measurement, period, and output type.
- Record source, sensor depth, aggregation interval, and missing-data handling
  in every report.
- Prefer transparent aggregation: daily mean, minimum, and maximum values are
  already stored beside the raw observations.
- Cite the project with `CITATION.cff`.

```````

### `flake.lock`

```````json
{
  "nodes": {
    "nixpkgs": {
      "locked": {
        "lastModified": 1,
        "narHash": "sha256-IWpaImuKa1YVOmnuPyyzbG6/Q6ZgKaOsP4sXmfTbkdQ=",
        "path": "/nix/store/l7wvb6rqjjxidjdk9yv9p1a075lvjhq9-nixos-25.11/nixos",
        "type": "path"
      },
      "original": {
        "path": "/nix/store/l7wvb6rqjjxidjdk9yv9p1a075lvjhq9-nixos-25.11/nixos",
        "type": "path"
      }
    },
    "root": {
      "inputs": {
        "nixpkgs": "nixpkgs"
      }
    }
  },
  "root": "root",
  "version": 7
}

```````

### `flake.nix`

```````nix
# Author: Лада Косова
{
  description = "Reproducible research environment for sensor temperature visualization";

  inputs.nixpkgs.url = "path:/nix/store/l7wvb6rqjjxidjdk9yv9p1a075lvjhq9-nixos-25.11/nixos";

  outputs = { self, nixpkgs }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "x86_64-darwin"
        "aarch64-darwin"
      ];

      forAllSystems = function:
        nixpkgs.lib.genAttrs systems
          (system: function nixpkgs.legacyPackages.${system});

      analysisPython = pkgs:
        pkgs.python311.withPackages (packages: with packages; [
          numpy
          pandas
          scipy
          matplotlib
          pytest
        ]);
    in
    {
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShellNoCC {
          packages = [
            (analysisPython pkgs)
            pkgs.black
            pkgs.ruff
            pkgs.gnumake
            pkgs.pandoc
            pkgs.typst
            pkgs.jq
            pkgs.shellcheck
          ];

          shellHook = ''
            export MATPLOTLIBRC="$PWD/styles/scientific.mplstyle"
            export PYTHONPATH="$PWD/scripts''${PYTHONPATH:+:$PYTHONPATH}"
            export MPLBACKEND=Agg
            printf '%s\n' "Sensor research environment ready (author: Лада Косова)"
          '';
        };
      });

      apps = forAllSystems (pkgs:
        let
          python = analysisPython pkgs;
        in
        {
          prepare-data = {
            type = "app";
            program = "${pkgs.writeShellScript "prepare-sensor-data" ''
              exec ${python}/bin/python ./scripts/build_daily_csv.py
            ''}";
          };
        });
    };
}

```````

### `notebooks/analysis-template.ipynb`

```````json
{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Temperature by depth\n",
    "\n",
    "Author: Лада Косова.\n",
    "\n",
    "This template loads the tidy daily dataset and prepares it for annual depth profiles."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "from pathlib import Path\n",
    "\n",
    "import pandas as pd\n",
    "\n",
    "data_path = Path.cwd().parent / \"data\" / \"daily_temperature_means.csv\"\n",
    "df = pd.read_csv(data_path, parse_dates=[\"date\"])\n",
    "df = df.sort_values([\"location\", \"date\", \"depth_cm\"])\n",
    "df.groupby([\"location\", \"depth_cm\"], dropna=False)[\"temp_mean_c\"].agg(\n",
    "    [\"count\", \"min\", \"mean\", \"max\"]\n",
    ")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "\n",
    "location = \"Тункинская долина\"\n",
    "subset = df.loc[df[\"location\"].eq(location)]\n",
    "matrix = subset.pivot(index=\"date\", columns=\"depth_cm\", values=\"temp_mean_c\")\n",
    "\n",
    "fig, ax = plt.subplots(figsize=(12, 5))\n",
    "mesh = ax.pcolormesh(matrix.index, matrix.columns, matrix.T, shading=\"nearest\", cmap=\"RdYlBu_r\")\n",
    "mesh.set_clim(matrix.min().min(), matrix.max().max())\n",
    "ax.invert_yaxis()\n",
    "ax.set_title(location)\n",
    "ax.set_xlabel(\"Date\")\n",
    "ax.set_ylabel(\"Depth, cm\")\n",
    "colorbar = fig.colorbar(mesh, ax=ax, pad=0.02)\n",
    "colorbar.set_label(\"Daily mean temperature, °C\")\n",
    "fig.autofmt_xdate()\n",
    "plt.show()"
   ]
  }
 ],
 "metadata": {
  "authors": [
   {
    "name": "Лада Косова"
   }
  ],
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "name": "python",
   "version": "3.11"
  },
  "title": "Sensor temperature analysis"
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

```````

### `notes/data-format.md`

```````markdown
# Source format

Author: Лада Косова.

- Файл: `*.csv.gz`; внутри — обычный CSV с запятой и заголовком.
- Обязательная колонка: `datetime` в ISO 8601.
- Остальные колонки — температурные каналы: `t0`, `t1`, ... или `t_0`, `t_1`, ...
- Каналы сопоставлены с глубинами по данным Анны Леонидовны:
  Тункинская долина (`termocosa_2024`) — 0–300 см с шагом 30 см;
  Боргойская степь, `termostatica_tc` — каналы `t1...t15` на 1, 19, 39, 59,
  79, 99, 119, 139, 159, 179, 199, 219, 239, 259 и 279 см;
  Боргойская степь, `termocosa_2025` — каналы `t1...t12` на 3, 28, 53, 78,
  103, 128, 153, 178, 203, 228, 253 и 278 см.
  Служебные `t0` в обоих архивах Боргойской степи исключены.
- Часть файлов за холодный период начинается без заголовка или пуста.
  Конвертер восстанавливает заголовок по числу полей первой валидной строки и
  отбрасывает строки, где время или температура не читаются.
- В дневном наборе для каждой даты, источника и канала считаются count, mean,
  min и max. Это убирает разную частоту измерений между приборами и делает
  годовой график компактным.
- В дневном CSV колонка `location` содержит название места, а `depth_cm` —
  глубину канала в сантиметрах.

```````

### `notes/visualization-options.md`

```````markdown
# Visualization options

Author: Лада Косова.

1. **Годовая тепловая матрица** — по горизонтали дата, по вертикали глубина,
   цвет — температура. Лучше всего показывает сезонную волну и переходы
   между слоями; делается как статичный PNG/SVG или веб-страницей.
2. **Интерактивная веб-страница** — тепловая матрица плюс линии и курсор,
   выбор места и канала, масштаб по дате. Подходит для регулярной работы с
   тремя базами и разными периодами.
3. **Фасетные линии** — отдельный малый график для каждой глубины, а места
   сравниваются цветом. Проще читать точные значения, но сложнее увидеть
   общую сезонную картину.
4. **Статичный PDF-отчёт** — по графику на место, плюс сводка и пропуски.
   Удобно для печати и отправки, но без интерактивного исследования данных.

Рекомендую тепловую матрицу с возможностью навести курсор на дату и канал:
она отвечает на главный вопрос — как температура менялась по глубине за год.

```````

### `pyproject.toml`

```````toml
[project]
name = "sensor-temperature-visualization"
version = "0.1.0"
description = "Research toolkit for submerged temperature-sensor visualization"
authors = [{ name = "Лада Косова" }]
requires-python = ">=3.11"
dependencies = []

[tool.black]
line-length = 88
target-version = ["py311"]

[tool.ruff]
line-length = 88
target-version = "py311"

[tool.ruff.lint]
select = ["B", "E", "F", "I", "UP"]

[tool.pytest.ini_options]
testpaths = ["tests"]

```````

### `scripts/audit_data_quality.py`

```````python
#!/usr/bin/env python3

# Author: Лада Косова

import csv
import gzip
import json
import math
import re
import statistics
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "data" / "daily_temperature_means.csv"
RAW_ROOT = ROOT / "assets" / "raw"
REPORT = ROOT / "assets" / "reports" / "data-quality-audit.json"
PHYSICAL_TEMPERATURE_RANGE_C = (-60.0, 45.0)

EXPECTED = {
    "termocosa_2024": {
        "location": "Тункинская долина",
        "start": date(2024, 12, 2),
        "end": date(2026, 11, 3),
        "depths": list(range(0, 301, 30)),
    },
    "termocosa_2025": {
        "location": "Боргойская степь (termocosa)",
        "start": date(2025, 9, 19),
        "end": date(2026, 11, 3),
        "depths": list(range(3, 279, 25)),
    },
    "termostatica_tc": {
        "location": "Боргойская степь (termostatica)",
        "start": date(2025, 9, 19),
        "end": date(2026, 11, 3),
        "depths": [1, 19, 39, 59, 79, 99, 119, 139, 159, 179, 199, 219, 239, 259, 279],
    },
}

RAW_BY_SOURCE = {
    "termocosa_2024": "zzcmcm789iygbqe946y9k5rsbr_termocosa_20241202-20261103",
    "termocosa_2025": "s467t5grh3ge3yxqt6wfxjtzny_termocosa_20250919-20261103",
    "termostatica_tc": (
        "xwwd1ssztifruk5oawucizos6w_termostatica_tc_2025-09-19-2026-11-03"
    ),
}


def date_range(start, end):
    return [start + timedelta(days=offset) for offset in range((end - start).days + 1)]


def contiguous_dates(dates):
    if not dates:
        return []
    ordered = sorted(dates)
    runs = [[ordered[0]]]
    for current in ordered[1:]:
        if current == runs[-1][-1] + timedelta(days=1):
            runs[-1].append(current)
        else:
            runs.append([current])
    return runs


def audit_daily_data():
    records = defaultdict(dict)
    duplicates = []
    order_violations = []
    physical_range_violations = []
    with DATASET.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        for row in reader:
            source = row["source"]
            day = date.fromisoformat(row["date"])
            depth = int(row["depth_cm"])
            key = (source, day, depth)
            if key in records[source]:
                duplicates.append(
                    {
                        "source": source,
                        "date": day.isoformat(),
                        "depth_cm": depth,
                    }
                )
                continue
            mean_temperature = float(row["temp_mean_c"])
            minimum_temperature = float(row["temp_min_c"])
            maximum_temperature = float(row["temp_max_c"])
            if not (minimum_temperature <= mean_temperature <= maximum_temperature):
                order_violations.append(key)
            if not (
                PHYSICAL_TEMPERATURE_RANGE_C[0]
                <= minimum_temperature
                <= PHYSICAL_TEMPERATURE_RANGE_C[1]
                and PHYSICAL_TEMPERATURE_RANGE_C[0]
                <= maximum_temperature
                <= PHYSICAL_TEMPERATURE_RANGE_C[1]
            ):
                physical_range_violations.append(key)
            records[source][key] = {
                "date": day,
                "location": row["location"],
                "sensor_column": row["sensor_column"],
                "reading_count": int(row["reading_count"]),
                "temp_mean_c": mean_temperature,
                "temp_min_c": minimum_temperature,
                "temp_max_c": maximum_temperature,
            }

    sources = {}
    for source, definition in EXPECTED.items():
        days = date_range(definition["start"], definition["end"])
        depths = definition["depths"]
        source_records = records[source]
        observed_days = {day for _, day, _ in source_records}
        missing_days = sorted(set(days) - observed_days)
        missing_depth_days = [
            (day, depth)
            for day in days
            for depth in depths
            if (source, day, depth) not in source_records
        ]
        missing_by_depth = Counter(depth for _, depth in missing_depth_days)
        longest_by_depth = {}
        for depth in depths:
            missing = [
                day for day in days if (source, day, depth) not in source_records
            ]
            runs = contiguous_dates(missing)
            longest_by_depth[str(depth)] = max(
                (
                    {
                        "start": run[0].isoformat(),
                        "end": run[-1].isoformat(),
                        "days": len(run),
                    }
                    for run in runs
                ),
                key=lambda item: item["days"],
                default=None,
            )
        counts = [item["reading_count"] for item in source_records.values()]
        low_coverage_threshold = math.ceil(statistics.median(counts) / 2)
        low_coverage = sorted(
            (
                {
                    "date": item["date"].isoformat(),
                    "depth_cm": depth,
                    "reading_count": item["reading_count"],
                }
                for (source_key, _, depth), item in source_records.items()
                if source_key == source
                and item["reading_count"] < low_coverage_threshold
            ),
            key=lambda item: (item["reading_count"], item["date"], item["depth_cm"]),
        )
        locations = {item["location"] for item in source_records.values()}
        observed_depths = {depth for _, _, depth in source_records}
        source_report = {
            "location": definition["location"],
            "locations_match_expected": locations == {definition["location"]},
            "depths_match_expected": sorted(observed_depths) == depths,
            "rows": len(source_records),
            "expected_days": len(days),
            "days_with_any_data": len(observed_days),
            "days_without_any_data": len(missing_days),
            "actual_date_min": min(observed_days).isoformat(),
            "actual_date_max": max(observed_days).isoformat(),
            "expected_date_min": definition["start"].isoformat(),
            "expected_date_max": definition["end"].isoformat(),
            "expected_depth_day_cells": len(days) * len(depths),
            "present_depth_day_cells": len(source_records),
            "missing_depth_day_cells": len(missing_depth_days),
            "missing_depth_days_when_day_exists": len(
                [
                    (day, depth)
                    for day, depth in missing_depth_days
                    if day in observed_days
                ]
            ),
            "missing_by_depth_cm": {
                str(depth): missing_by_depth[depth] for depth in depths
            },
            "longest_gap_by_depth_cm": longest_by_depth,
            "fully_missing_date_runs": [
                {
                    "start": run[0].isoformat(),
                    "end": run[-1].isoformat(),
                    "days": len(run),
                }
                for run in contiguous_dates(missing_days)
            ],
            "reading_count_min": min(counts),
            "reading_count_median": statistics.median(counts),
            "reading_count_max": max(counts),
            "low_coverage_threshold_strict": low_coverage_threshold,
            "low_coverage_rows": low_coverage[:30],
            "temperature_order_violations": sum(
                1 for key in order_violations if key[0] == source
            ),
            "temperature_range_violations": sum(
                1 for key in physical_range_violations if key[0] == source
            ),
        }
        sources[source] = source_report
    return {
        "duplicate_date_source_depth_rows": duplicates,
        "temperature_order_violation_rows": len(order_violations),
        "physical_temperature_range_c": PHYSICAL_TEMPERATURE_RANGE_C,
        "temperature_range_violation_rows": len(physical_range_violations),
        "sources": sources,
    }


def audit_raw_files():
    sources = {}
    for source, folder in RAW_BY_SOURCE.items():
        raw_dir = RAW_ROOT / folder
        expected_days = set(
            date_range(EXPECTED[source]["start"], EXPECTED[source]["end"])
        )
        file_dates = set()
        headerless_files = []
        wrong_date_files = []
        files_without_selected_values = []
        valid_values_by_day = defaultdict(int)
        for path in raw_dir.glob("*.csv.gz"):
            match = re.search(r"_(\d{4}-\d{2}-\d{2})\.csv\.gz$", path.name)
            if match:
                filename_day = date.fromisoformat(match.group(1))
                file_dates.add(filename_day)
            header_seen = False
            first_data_row = None
            valid_selected_values = 0
            last_timestamp = None
            with gzip.open(
                path, "rt", encoding="utf-8-sig", errors="replace", newline=""
            ) as stream:
                reader = csv.reader(stream)
                for row_number, values in enumerate(reader):
                    if not values:
                        continue
                    if (
                        not header_seen
                        and row_number == 0
                        and values[0].strip().lower() == "datetime"
                    ):
                        header_seen = True
                        continue
                    if first_data_row is None:
                        first_data_row = values
                    try:
                        timestamp = date.fromisoformat(values[0].split("T", 1)[0])
                    except (IndexError, ValueError):
                        continue
                    last_timestamp = timestamp
                    valid_selected_values += sum(
                        1 for value in values[1:] if try_parse_temperature(value)
                    )
            if match and last_timestamp is not None and last_timestamp != filename_day:
                wrong_date_files.append(path.name)
            if not header_seen and first_data_row is not None:
                headerless_files.append(path.name)
            if valid_selected_values == 0:
                files_without_selected_values.append(path.name)
            elif match:
                valid_values_by_day[filename_day] += valid_selected_values
        no_file_days = sorted(expected_days - file_dates)
        no_valid_value_days = sorted(
            day for day in file_dates if valid_values_by_day[day] == 0
        )
        missing_day_reasons = {
            "no_raw_file": [day.isoformat() for day in no_file_days],
            "raw_file_without_selected_values": [
                day.isoformat() for day in no_valid_value_days
            ],
        }
        sources[source] = {
            "raw_files": len(list(raw_dir.glob("*.csv.gz"))),
            "raw_file_dates": len(file_dates),
            "files_with_timestamp_but_no_selected_values": len(
                files_without_selected_values
            ),
            "headerless_files": len(headerless_files),
            "headerless_file_names": headerless_files,
            "wrong_date_files": wrong_date_files,
            "files_without_selected_values": len(files_without_selected_values),
            "files_without_selected_values_dates": sorted(
                path.name[path.name.rfind("_") + 1 : -7]
                for path in raw_dir.glob("*.csv.gz")
                if path.name in files_without_selected_values
            ),
            "missing_day_reasons": missing_day_reasons,
        }
    return sources


def try_parse_temperature(value):
    try:
        return math.isfinite(float(value))
    except (TypeError, ValueError):
        return False


def main():
    audit = audit_daily_data()
    audit["raw_inventory"] = audit_raw_files()
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(
        json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"report={REPORT.relative_to(ROOT)}")
    for source, item in audit["sources"].items():
        print(
            f"{source}: rows={item['rows']} "
            f"missing_depth_days={item['missing_depth_day_cells']} "
            f"missing_calendar_days={item['days_without_any_data']}"
        )


if __name__ == "__main__":
    main()

```````

### `scripts/build_daily_csv.py`

```````python
#!/usr/bin/env python3

# Author: Лада Косова

import csv
import gzip
import math
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_ROOT = ROOT / "assets" / "raw"
OUTPUT = ROOT / "data" / "daily_temperature_means.csv"
TERMOSTATICA_FOLDER = "xwwd1ssztifruk5oawucizos6w_termostatica_tc_2025-09-19-2026-11-03"
PHYSICAL_TEMPERATURE_RANGE_C = (-60.0, 45.0)
CORRUPTED_LOGGER_ROWS = {
    ("termocosa_2024", "2025-02-09T04:51:00"),
}

SOURCE_BY_FOLDER = {
    "s467t5grh3ge3yxqt6wfxjtzny_termocosa_20250919-20261103": "termocosa_2025",
    TERMOSTATICA_FOLDER: "termostatica_tc",
    "zzcmcm789iygbqe946y9k5rsbr_termocosa_20241202-20261103": "termocosa_2024",
}

LOCATION_BY_SOURCE = {
    "termocosa_2024": "Тункинская долина",
    "termocosa_2025": "Боргойская степь (termocosa)",
    "termostatica_tc": "Боргойская степь (termostatica)",
}

DEPTHS_BY_SOURCE = {
    "termocosa_2024": {index: depth for index, depth in enumerate(range(0, 301, 30))},
    "termocosa_2025": dict(
        zip(
            range(1, 13),
            (3, 28, 53, 78, 103, 128, 153, 178, 203, 228, 253, 278),
            strict=True,
        )
    ),
    "termostatica_tc": dict(
        zip(
            range(1, 16),
            (1, 19, 39, 59, 79, 99, 119, 139, 159, 179, 199, 219, 239, 259, 279),
            strict=True,
        )
    ),
}


def parse_timestamp(value):
    return datetime.fromisoformat(value)


def parse_temperature(value):
    try:
        temperature = float(value)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(temperature):
        return None
    minimum_temperature, maximum_temperature = PHYSICAL_TEMPERATURE_RANGE_C
    return (
        temperature
        if minimum_temperature <= temperature <= maximum_temperature
        else None
    )


def read_file(path):
    with gzip.open(
        path, "rt", encoding="utf-8-sig", errors="replace", newline=""
    ) as stream:
        reader = csv.reader(stream)
        header = None

        for row_number, values in enumerate(reader):
            if not values or len(values) < 2:
                continue
            if row_number == 0 and values[0] == "datetime":
                header = values
                continue
            try:
                timestamp = parse_timestamp(values[0])
            except ValueError:
                continue
            if header is None:
                header = [
                    "datetime",
                    *(f"channel_{index}" for index in range(1, len(values))),
                ]
            temperatures = {
                index: parse_temperature(value)
                for index, value in enumerate(values[1:])
            }
            yield timestamp, temperatures


def main():
    grouped = defaultdict(list)
    processed_files = 0
    empty_files = 0
    rejected_rows = 0

    for source_dir in sorted(RAW_ROOT.iterdir()):
        if not source_dir.is_dir():
            continue
        source = SOURCE_BY_FOLDER[source_dir.name]
        for path in source_dir.glob("*.csv.gz"):
            records = 0
            for timestamp, temperatures in read_file(path):
                if (source, timestamp.isoformat()) in CORRUPTED_LOGGER_ROWS:
                    rejected_rows += 1
                    continue
                date = timestamp.date().isoformat()
                valid_readings = False
                for sensor_index, temperature in temperatures.items():
                    if (
                        sensor_index in DEPTHS_BY_SOURCE[source]
                        and temperature is not None
                    ):
                        grouped[(source, date, sensor_index)].append(temperature)
                        valid_readings = True
                if valid_readings:
                    records += 1
            if records:
                processed_files += 1
            else:
                empty_files += 1

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(
            [
                "date",
                "location",
                "source",
                "sensor_column",
                "depth_cm",
                "reading_count",
                "temp_mean_c",
                "temp_min_c",
                "temp_max_c",
            ]
        )
        for (source, date, sensor_index), values in sorted(grouped.items()):
            writer.writerow(
                [
                    date,
                    LOCATION_BY_SOURCE[source],
                    source,
                    f"t{sensor_index}",
                    DEPTHS_BY_SOURCE[source][sensor_index],
                    len(values),
                    f"{sum(values) / len(values):.4f}",
                    f"{min(values):.4f}",
                    f"{max(values):.4f}",
                ]
            )

    print(f"files_with_data={processed_files}")
    print(f"empty_or_invalid_files={empty_files}")
    print(f"output_rows={len(grouped)}")
    print(f"rejected_logger_rows={rejected_rows}")


if __name__ == "__main__":
    main()

```````

### `scripts/make_intermediate_figures.py`

```````python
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

```````

### `scripts/make_source_bundle.py`

```````python
#!/usr/bin/env python3

# Author: Лада Косова

import subprocess
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "reports" / "source-code-snapshot.md"

INCLUDED_PREFIXES = (
    ".envrc",
    ".gitignore",
    "AGENTS.md",
    "CITATION.cff",
    "Makefile",
    "PLAN.md",
    "README.md",
    "STATUS.md",
    "assets/figures/.gitkeep",
    "assets/figures/README.md",
    "docs/",
    "flake.lock",
    "flake.nix",
    "notebooks/",
    "notes/",
    "pyproject.toml",
    "scripts/",
    "styles/",
)

LANGUAGE_BY_SUFFIX = {
    ".cff": "yaml",
    ".envrc": "shell",
    ".ipynb": "json",
    ".lock": "json",
    ".md": "markdown",
    ".mplstyle": "properties",
    ".nix": "nix",
    ".py": "python",
    ".toml": "toml",
}

LANGUAGE_BY_NAME = {
    ".gitignore": "text",
    "Makefile": "makefile",
}


def git_text(*arguments):
    return subprocess.check_output(
        ["git", *arguments],
        cwd=ROOT,
        text=True,
    ).strip()


def language_for(path):
    if path.name in LANGUAGE_BY_NAME:
        return LANGUAGE_BY_NAME[path.name]
    return LANGUAGE_BY_SUFFIX.get(path.suffix, "text")


def included(path):
    return path.startswith(INCLUDED_PREFIXES)


def main():
    tracked_paths = git_text("ls-files", "-z").split("\0")
    selected_paths = sorted(path for path in tracked_paths if included(path))
    branch = git_text("branch", "--show-current")
    commit = git_text("rev-parse", "--short", "HEAD")
    generated_at = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")

    sections = [
        "# Source code snapshot",
        "",
        "Project: `sensor-temperature-visualization`.",
        f"Branch: `{branch}`.",
        f"Source commit: `{commit}`.",
        f"Generated: {generated_at}.",
        "Author: Лада Косова.",
        "",
        "This snapshot contains source code, configuration, documentation, and",
        "reproducibility files. It does not contain binary figures, generated",
        "reports, source archives, or the large tidy CSV. Rebuild data with",
        "`make data`, audit it with `make audit`, and rebuild figures with",
        "`make figures` inside `nix develop`.",
        "",
        "## Files",
        "",
    ]

    for relative_path in selected_paths:
        path = ROOT / relative_path
        content = path.read_text(encoding="utf-8")
        fence = "```````"
        sections.extend(
            [
                f"### `{relative_path}`",
                "",
                f"{fence}{language_for(path)}",
                content,
                fence,
                "",
            ]
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(sections), encoding="utf-8")
    print(f"bundle={OUTPUT.relative_to(ROOT)}")
    print(f"files={len(selected_paths)}")
    print(f"bytes={OUTPUT.stat().st_size}")


if __name__ == "__main__":
    main()

```````

### `styles/scientific.mplstyle`

```````properties
# Author: Лада Косова

figure.facecolor: white
figure.dpi: 120
figure.titlesize: 16
axes.facecolor: white
axes.grid: true
axes.titlesize: 14
axes.labelsize: 12
axes.labelcolor: "#1b1b1b"
axes.edgecolor: "#5f6368"
axes.spines.top: false
axes.spines.right: false
grid.color: "#d9d9d9"
grid.alpha: 0.45
legend.frameon: false
legend.fontsize: 10
xtick.labelsize: 10
ytick.labelsize: 10
savefig.dpi: 300
savefig.bbox: tight
savefig.facecolor: white

```````
