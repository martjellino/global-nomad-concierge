install:
	uv sync

run:
	uv run uvicorn main:app --reload

format:
	uv run ruff format .

lint:
	uv run ruff check .

clean:
	rm -rf __pycache__ .pytest_cache .ruff_cache

.PHONY: install run format lint clean
