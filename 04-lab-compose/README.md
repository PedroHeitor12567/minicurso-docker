# 04 — Laboratório: API + PostgreSQL com Compose

Até agora, para subir um banco você precisou de `docker network create`, `docker volume create` e um `docker run` enorme. Com o **Compose**, tudo isso fica descrito em um arquivo e sobe com um comando.

```
04-lab-compose/
├── src/              ← API de tarefas (já pronta)
├── Dockerfile        ← já pronto
├── .dockerignore
├── .env.example      ← modelo das variáveis
├── compose.yaml      ← você vai completar este
└── solucao/
```

## 1. Configure as variáveis

```bash
cp .env.example .env
```

Abra o `.env` e troque `troque-esta-senha` por uma senha sua. Use só letras e números (símbolos como `@` ou `/` quebram a URL de conexão).

> No Windows (PowerShell), use `Copy-Item .env.example .env`.

> 🔒 O `.env` tem senha, então **nunca** vai para o Git. Só o `.env.example`, sem senha real, é versionado. Confira o `.gitignore` na raiz.

## 2. Complete o compose.yaml

> ⚠️ Antes: a etapa 02 usa a porta 8000. Rode `docker ps` e pare o que sobrou (`docker stop minha-api`), senão dá `port is already allocated`.

Preencha os 5 `TODO`s (use o `Dockerfile` e o `.env` como referência). Para validar o arquivo sem subir nada:

```bash
docker compose config
```

Se aparecer erro, ele diz a linha.

## 3. Suba tudo

```bash
docker compose up --build -d
docker compose ps
docker compose logs -f api   # Ctrl+C para sair
```

## 4. Teste a API

Abra <http://localhost:8000/docs>. Por lá você consegue:

- `POST /tarefas` → crie algumas tarefas
- `GET /tarefas` → liste as tarefas

Ou pelo terminal:

```bash
curl -X POST http://localhost:8000/tarefas -H "Content-Type: application/json" -d '{"titulo": "Aprender Docker"}'
curl http://localhost:8000/tarefas
```

## 5. Os dados sobrevivem?

```bash
docker compose down
docker compose up -d
```

> 🤔 **Preveja:** suas tarefas continuam lá? Confira em `GET /tarefas`.

## 6. Agora apagando de verdade

```bash
docker compose down -v
docker compose up -d
```

> 🤔 **Preveja:** e agora? O que o `-v` fez?

## Travou?

```bash
cp solucao/compose.yaml .
```

## ✅ Você terminou esta etapa se sabe responder

1. Por que a `DATABASE_URL` usa `db` como endereço, e não `localhost`?
2. Por que a porta 5432 do banco não precisa ser publicada?
3. Para que serve o volume `postgres_data`?
4. Se já temos `depends_on`, por que a API ainda tenta reconectar várias vezes (olhe a função `conectar` em `src/main.py`)?
5. O que acontece com os dados quando você roda `docker compose down -v`?

Ao terminar: `docker compose down`
