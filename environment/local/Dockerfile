FROM python:3.12-slim-trixie

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

COPY . /app

WORKDIR /app

RUN uv sync --locked

CMD ["uv", "run", "uvicorn", "synapse.main:app", "--host", "0.0.0.0", "--port", "8000"]