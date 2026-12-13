# Author: Лада Косова
PYTHON := python

.PHONY: data audit figures report site format lint check setup-hooks publish

data:
	$(PYTHON) scripts/build_daily_csv.py

audit:
	$(PYTHON) scripts/audit_data_quality.py

figures:
	$(PYTHON) scripts/make_intermediate_figures.py

report:
	$(PYTHON) scripts/build_report.py

site: report
	$(PYTHON) scripts/build_site.py

format:
	black scripts

lint:
	ruff check scripts
	$(PYTHON) -m compileall -q scripts

check: lint

setup-hooks:
	git config core.hooksPath "$$(git rev-parse --show-prefix).githooks"

publish:
	test -n "$(FILE)"
	mm post --thread $${MM_THREAD_ID:?Set MM_THREAD_ID} --file "$(FILE)"
