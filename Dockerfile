FROM python:3.12-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get --no-install-recommends install -y \
    gcc \
    libpq-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

COPY pyproject.toml uv.lock* ./

RUN uv sync --no-dev --frozen

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV APP_HOME=/home/app/agtec_saas

RUN apt-get update && apt-get --no-install-recommends install -y \
    libpq5 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p $APP_HOME/static $APP_HOME/media \
    && adduser -u 5678 --disabled-password --gecos "" appuser \
    && chown -R appuser $APP_HOME

COPY --from=builder /app/.venv /app/.venv
COPY . $APP_HOME

WORKDIR $APP_HOME

ENV PATH="/app/.venv/bin:$PATH"

USER appuser

EXPOSE 8000

CMD ["gunicorn", "-b", "0.0.0.0:8000", "--workers=2", "base.wsgi:application", "--name=agtec_saas"]
