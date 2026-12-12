# Author: Лада Косова
PYTHON := python

.PHONY: data figures format lint check publish

data:
	$(PYTHON) scripts/build_daily_csv.py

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
