# 01 — Comandos essenciais

Nesta etapa não tem arquivo nenhum: só terminal. Antes de cada comando, **tente prever o que vai acontecer**.

## 1. Seu primeiro servidor

```bash
docker run --name site-teste -d -p 8080:80 nginx:alpine
```

| Parte | Significado |
|---|---|
| `--name site-teste` | dá um nome ao container |
| `-d` | roda em segundo plano |
| `-p 8080:80` | porta 8080 do **seu computador** → porta 80 **do container** |
| `nginx:alpine` | imagem usada |

Abra <http://localhost:8080> no navegador.

> 🤔 **Preveja:** e se você acessar <http://localhost:80>? Por quê?

## 2. O que está rodando?

```bash
docker ps        # containers em execução
docker ps -a     # todos, inclusive parados
docker image ls  # imagens baixadas
```

## 3. Olhando por dentro

```bash
docker logs site-teste          # recarregue a página e rode de novo
docker logs -f site-teste       # acompanha ao vivo (Ctrl+C para sair)
docker exec -it site-teste sh   # abre um terminal DENTRO do container
```

Dentro do container, rode `ls /usr/share/nginx/html` e depois `exit`.

```bash
docker inspect site-teste   # todos os detalhes em JSON
docker stats                # consumo de CPU e memória (Ctrl+C para sair)
```

## 4. Ciclo de vida

```bash
docker stop site-teste
docker ps          # 🤔 ele aparece?
docker ps -a       # 🤔 e aqui?
docker start site-teste
docker stop site-teste
docker rm site-teste
```

> 🤔 **Preveja:** depois do `docker rm`, a imagem `nginx:alpine` ainda existe? Confira com `docker image ls`.

## ✅ Você terminou esta etapa se sabe responder

1. Qual a diferença entre **imagem** e **container**?
2. No `-p 8080:80`, qual número é do seu computador e qual é do container?
3. Qual a diferença entre `docker stop` e `docker rm`?
