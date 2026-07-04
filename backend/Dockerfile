FROM python:3.11.9-slim

RUN useradd -m appuser

WORKDIR /app
COPY . .

RUN chown -R appuser:appuser /app
USER appuser

CMD ["python", "app.py"]