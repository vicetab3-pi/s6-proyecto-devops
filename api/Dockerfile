FROM python:3.12-slim

WORKDIR /app

# Evitar archivos .pyc, almacenar logs en tiempo real y fijar ruta de módulos
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    API_PORT=5000

COPY src/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY tests/ ./tests/

EXPOSE 5000

CMD ["python", "-m", "flask", "--app", "src.app", "run", "--host=0.0.0.0", "--port=5000"]
