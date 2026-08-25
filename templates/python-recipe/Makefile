.PHONY: setup run deploy teardown fmt

VENV := .venv
PY := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

setup:
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

run:
	$(PY) src/app.py

fmt:
	ruff format .
	ruff check --fix .

deploy:
	terraform -chdir=infra init
	terraform -chdir=infra apply

teardown:
	terraform -chdir=infra destroy
