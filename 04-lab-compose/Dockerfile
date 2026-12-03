# Este Dockerfile já vem pronto: você escreveu um igual na etapa 02.
# Novidade: a aplicação roda com um usuário sem privilégios (não-root).
FROM python:3.12-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ .

# Cria um usuário comum e passa a usar ele
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
