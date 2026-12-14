.DEFAULT_GOAL := all

CONDA ?= conda
QUARTO ?= quarto
ENV_NAME := team22-berkeley
RUN ?= $(CONDA) run --no-capture-output -n $(ENV_NAME)
NOTEBOOKS := main.ipynb $(sort $(wildcard notebooks/*.ipynb))

.PHONY: env all test notebooks refresh-notebooks site help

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

refresh-notebooks:
	$(RUN) python -m nbconvert --to notebook --execute --inplace \
		--ExecutePreprocessor.kernel_name=python3 \
		--ExecutePreprocessor.timeout=180 $(NOTEBOOKS)

site:
	$(QUARTO) render

help:
	@printf '%s\n' \
		'make env        Create or update the Conda environment' \
		'make all        Run tests and execute all notebooks' \
		'make test       Run the Python test suite' \
		'make notebooks  Execute notebooks and regenerate analysis outputs' \
		'make refresh-notebooks  Execute and save notebook outputs for the website' \
		'make site       Render the Quarto website to _site/'
