FROM python:3.12-slim

EXPOSE 8000

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV APP_HOME=/app/agtec_saas

RUN apt-get update && apt-get --no-install-recommends install -y \
    gcc \
    libpq-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

RUN mkdir -p $APP_HOME/static $APP_HOME/media \
    && adduser -u 5678 --disabled-password --gecos "" appuser \
    && chown -R appuser $APP_HOME

WORKDIR $APP_HOME

COPY pyproject.toml uv.lock* ./

RUN uv sync --frozen

ENV PATH="/app/agtec_saas/.venv/bin:$PATH"

USER appuser

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
