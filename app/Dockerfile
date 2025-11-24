# Базовий образ Python
FROM python:3.12-slim

# Встановлюємо залежності системи
RUN apt-get update && apt-get install -y build-essential libpq-dev

# Робоча директорія
WORKDIR /app

# Копіюємо залежності
COPY requirements.txt .

# Встановлюємо залежності
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо код застосунку
COPY . .

# ЗАПУСК FastAPI-сервер
CMD ["uvicorn", "server_db:app", "--host", "0.0.0.0", "--port", "8080"]
