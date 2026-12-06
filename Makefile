PYTHON ?= python

.PHONY: check format lint test coverage compile

check:
	$(PYTHON) scripts/check_repo.py

format:
	$(PYTHON) -m ruff format .

lint:
	$(PYTHON) -m ruff check .

test:
	$(PYTHON) -m pytest -q

coverage:
	$(PYTHON) -m pytest --cov=. --cov-report=term-missing -q

compile:
	$(PYTHON) -m compileall -q .
