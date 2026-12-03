FROM python:3.12-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1

# Dependências primeiro: se só o código mudar, o Docker reaproveita esta camada
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Depois o código
COPY app/ .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
