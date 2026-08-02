# syntax=docker/dockerfile:1

FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml uv.lock ./
RUN pip install uv && uv sync --no-install-project --frozen

COPY src/ ./src/
COPY tests/ ./tests/

RUN uv sync

CMD ["python", "-m", "ai_learning", "train"]