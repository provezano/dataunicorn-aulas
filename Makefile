.PHONY: hooks lint test links ci garantias
hooks:  ## instala as conferências de cada commit
	uv run pre-commit install
lint:
	uv run --locked ruff check .
	uv run --locked ruff format --check .
test:
	uv run --locked pytest -q
links:
	uv run --locked python scripts/confere_links.py
garantias:  ## testa os dados públicos com o pdftotext instalado
	CONFERIR_GARANTIAS=1 uv run --locked pytest -q tests/test_garantias_pdf.py
ci: lint test
