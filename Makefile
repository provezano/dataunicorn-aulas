.PHONY: hooks lint test links ci
hooks:  ## instala as conferências de cada commit
	uv run pre-commit install
lint:
	uv run --locked ruff check .
	uv run --locked ruff format --check .
test:
	uv run --locked pytest -q
links:
	uv run --locked python scripts/confere_links.py
ci: lint test
