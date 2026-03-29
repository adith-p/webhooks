FROM python:3.13.12-slim-bookworm

ENV PYTHONUNBUFFERED=1 \ 
	PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
	build-essential \
	curl \
	&& rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

COPY requirements.txt .

RUN uv pip install -r requirements.txt --system

COPY . .

EXPOSE 8000

CMD [ "python", "manage.py","runserver", "0.0.0.0:8000" ]
