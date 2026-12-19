.DEFAULT_GOAL := help

PYTHON ?= python3
SYNC_SKILLS := scripts/sync-skills.py
FORCE ?=
DEST ?=
SOURCE ?=

.PHONY: help sync-skills

help:
	@echo "sync-skills          Flatten library/skills into ~/.agents/skills"
	@echo "sync-skills FORCE=1  Overwrite destination skills that differ"
	@echo "Optional: DEST=/path SOURCE=/path"

sync-skills:
	$(PYTHON) $(SYNC_SKILLS) $(if $(filter 1 true yes,$(FORCE)),--force) $(if $(DEST),--dest "$(DEST)") $(if $(SOURCE),--source "$(SOURCE)")
