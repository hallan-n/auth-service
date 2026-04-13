.PHONY: alembic

alembic:
	PYTHONPATH=app uv run alembic revision --autogenerate -m "auto migration"
	PYTHONPATH=app uv run alembic upgrade head

ruff:
	uv run ruff check . --fix
	uv run ruff format .

run:
	PYTHONPATH=. uv run python3 app/main.py