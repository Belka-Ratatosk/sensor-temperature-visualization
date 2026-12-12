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
