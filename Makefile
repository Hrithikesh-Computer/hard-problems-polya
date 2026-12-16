PYTHON ?= uv run --no-project --no-sync python
UV ?= uv

.PHONY: setup check format lint test coverage compile demo evidence

setup:
	$(UV) venv --allow-existing
	$(UV) pip install --require-hashes -r requirements-dev.lock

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

demo:
	$(PYTHON) scripts/demo.py

evidence:
	$(PYTHON) scripts/update_evidence.py
