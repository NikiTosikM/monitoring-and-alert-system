FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY pyproject.toml uv.lock .env ./

RUN uv sync --frozen --no-dev

COPY src/ ./src/

CMD ["uv", "run", "--no-sync", "python", "src/main.py"]