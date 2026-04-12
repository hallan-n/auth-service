.PHONY: alembic

alembic:
	PYTHONPATH=app uv run alembic revision --autogenerate -m "auto migration"
	PYTHONPATH=app uv run alembic upgrade head

ruff:
	uv run ruff check . --fix
	uv run ruff format .

run:
	PYTHONPATH=app uv run uvicorn main:app --reload