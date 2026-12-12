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
