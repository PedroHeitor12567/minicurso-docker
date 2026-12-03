# Desafio final

Agora sem roteiro. Pegue **um projeto seu** (um trabalho do curso, um projeto pessoal, qualquer API) e coloque ele no Docker.

## Requisitos

Sua aplicação deve ter dois serviços no Compose: `api` e `db`.

- [ ] A API tem um `Dockerfile` próprio
- [ ] Existe um `.dockerignore`
- [ ] A API se conecta ao banco **pelo nome do serviço** (`db`)
- [ ] O banco usa um **volume nomeado**
- [ ] A porta do banco **não** é publicada
- [ ] O serviço `db` tem `healthcheck`, e a API espera ele ficar saudável
- [ ] Senhas ficam em um `.env` que **não** vai para o Git (versione só o `.env.example`)

## O que entregar

1. `compose.yaml`, `Dockerfile`, `.dockerignore` e `.env.example`
2. Um `README.md` com:
   - como rodar o projeto do zero
   - como parar o projeto **sem perder** os dados
   - como apagar os dados de propósito

## Não tem projeto com banco?

Use a API da etapa 04 como base e adicione um terceiro serviço: o [Adminer](https://hub.docker.com/_/adminer), uma interface web para ver o banco. Ele deve ser acessível em `http://localhost:8080`.
