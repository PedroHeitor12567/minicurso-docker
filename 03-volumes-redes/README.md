# 03 — Volumes e redes

Dois problemas para resolver:

1. **Containers são descartáveis.** Se o container for removido, o que estava dentro dele some. Como guardar os dados de um banco?
2. **Containers são isolados.** Como uma API encontra o banco de dados?

---

## Parte A — Dados que somem

```bash
docker run --name banco-temp -d -e POSTGRES_PASSWORD=senha-local postgres:16
```

Espere o banco ficar pronto (`docker exec banco-temp pg_isready -U postgres` deve responder `accepting connections`) e crie uma tabela com um dado:

```bash
docker exec -it banco-temp psql -U postgres -c "CREATE TABLE alunos (nome text); INSERT INTO alunos VALUES ('Maria');"
docker exec -it banco-temp psql -U postgres -c "SELECT * FROM alunos;"
```

Agora remova e crie de novo:

```bash
docker rm -f banco-temp
docker run --name banco-temp -d -e POSTGRES_PASSWORD=senha-local postgres:16
```

> 🤔 **Preveja:** a Maria ainda está lá? Rode o `SELECT` de novo e confira.

```bash
docker rm -f banco-temp
```

## Parte B — Volume nomeado

```bash
docker volume create dados-postgres
docker run --name banco -d -e POSTGRES_PASSWORD=senha-local \
  -v dados-postgres:/var/lib/postgresql/data postgres:16
```

Espere o banco iniciar e repita os passos da Parte A, agora com o container `banco`:

```bash
docker exec banco psql -U postgres -c "CREATE TABLE alunos (nome text); INSERT INTO alunos VALUES ('Maria');"
docker rm -f banco
docker run --name banco -d -e POSTGRES_PASSWORD=senha-local   -v dados-postgres:/var/lib/postgresql/data postgres:16
docker exec banco psql -U postgres -c "SELECT * FROM alunos;"   # espere uns segundos antes
```

> 🤔 **Preveja:** e agora, a Maria sobreviveu?

```bash
docker volume ls
docker rm -f banco
```

> ⚠️ O volume continua existindo mesmo sem container. Só some com `docker volume rm dados-postgres` — faça isso ao final da aula para liberar espaço.

## Parte C — Bind mount (seu código dentro do container)

Volta para a pasta da etapa 02 e rode:

```bash
cd ../02-dockerfile/app
docker run --rm -it -v "$PWD":/app -w /app python:3.12-slim sh
```

Dentro do container, rode `ls`. Os arquivos são do **seu computador**. Crie um arquivo lá dentro (`touch criado-no-container.txt`), saia com `exit` e veja se ele aparece na sua pasta.

> No **PowerShell** do Windows, troque `"$PWD"` por `${PWD}`. As linhas com `\` no fim também: no PowerShell, junte tudo em uma linha só (ou use `` ` `` no lugar da `\`).

## Parte D — Containers conversando

```bash
docker network create minha-rede
docker run -d --name web --network minha-rede nginx:alpine
```

Agora, de **outro** container na mesma rede:

```bash
docker run --rm --network minha-rede alpine:3.20 wget -qO- http://web
```

> 🤔 **Repare:** não usamos `-p` em lugar nenhum. Por que funcionou?

Agora tente de um container **fora** da rede:

```bash
docker run --rm alpine:3.20 wget -qO- http://web
```

Limpeza:

```bash
docker rm -f web
docker network rm minha-rede
```

## ✅ Você terminou esta etapa se sabe responder

1. Onde ficam os dados de um container que não usa volume?
2. Qual a diferença entre **volume** e **bind mount**?
3. Por que o `wget http://web` funcionou sem publicar porta nenhuma?
