.DEFAULT_GOAL := help

VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip
SYNC_SKILLS := scripts/sync-skills.py
FORCE ?=
DEST ?=
SOURCE ?=

.PHONY: help deps sync-skills

help:
	@echo "sync-skills          Flatten library/skills into ~/.agents/skills"
	@echo "sync-skills FORCE=1  Overwrite destination skills that differ"
	@echo "Optional: DEST=/path SOURCE=/path"

deps:
	@test -x $(PYTHON) || python3 -m venv $(VENV)
	@$(PYTHON) -c "import rich" >/dev/null 2>&1 || $(PIP) install -q -r requirements.txt

sync-skills: deps
	@$(PYTHON) $(SYNC_SKILLS) $(if $(filter 1 true yes,$(FORCE)),--force) $(if $(DEST),--dest "$(DEST)") $(if $(SOURCE),--source "$(SOURCE)")
