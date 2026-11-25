FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies for Postgres
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq-dev gcc \
 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

# This runs the stub file you just created. Person A/B will change "config.wsgi" later if their Django project is named differently.
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]