FROM ghcr.io/astral-sh/uv:python3.14-trixie-slim

WORKDIR /app/

ENV UV_NO_CACHE=1 \
    PATH="/app/.venv/bin:$PATH"

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY . .

EXPOSE 8000

CMD ["python", "main.py"]
