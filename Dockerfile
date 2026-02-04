FROM python:3.12-slim-trixie
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .

# RUN wget -qO- https://astral.sh/uv/install.sh | sh

RUN uv run pip install --no-cache-dir -r requirements.txt

COPY code_bin/ ./code_bin

CMD ["python", "-u", "code_bin/functions.py"]
