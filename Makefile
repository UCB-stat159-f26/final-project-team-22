.DEFAULT_GOAL := all

CONDA ?= conda
ENV_NAME := team22-berkeley
RUN ?= $(CONDA) run --no-capture-output -n $(ENV_NAME)
NOTEBOOKS := main.ipynb $(sort $(wildcard notebooks/*.ipynb))

.PHONY: env all test notebooks

env:
	$(CONDA) env update --name $(ENV_NAME) --file environment.yml

all: test notebooks

test:
	$(RUN) python -m pytest

notebooks:
	@set -eu; \
	output_dir=$$(mktemp -d); \
	trap 'rm -rf "$$output_dir"' EXIT; \
	for notebook in $(NOTEBOOKS); do \
		$(RUN) python -m nbconvert --to notebook --execute \
			--ExecutePreprocessor.kernel_name=python3 \
			--ExecutePreprocessor.timeout=180 \
			--output-dir="$$output_dir" "$$notebook"; \
	done
