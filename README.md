# Minicurso Docker — Laboratório

Repositório de apoio do minicurso. Cada pasta é uma etapa da aula e tem um `README.md` com os exercícios.

| Pasta | O que você vai praticar |
|---|---|
| `01-comandos/` | Rodar, inspecionar, parar e remover containers |
| `02-dockerfile/` | Escrever um Dockerfile e construir sua própria imagem |
| `03-volumes-redes/` | Guardar dados fora do container e fazer containers conversarem |
| `04-lab-compose/` | Subir uma API + PostgreSQL com um único comando |
| `desafio/` | Desafio final para fazer sozinho |

Nas etapas em que você escreve código, existe uma pasta `solucao/`. Tente primeiro sem olhar. Se travar, copie a solução e continue acompanhando.

---

## Antes da aula (obrigatório)

Faça isto **em casa**, com calma. Na aula não vai dar tempo de instalar nada.

### 1. Instale o Docker

- **Windows / macOS:** instale o [Docker Desktop](https://docs.docker.com/desktop/). No Windows, ative a integração com WSL 2.
- **Linux:** siga a [documentação oficial](https://docs.docker.com/engine/install/) da sua distribuição e instale também o plugin `docker compose`.

### 2. Verifique a instalação

```bash
docker --version
docker compose version
docker run hello-world
```

Se o último comando mostrar `Hello from Docker!`, está tudo certo.

### 3. Baixe as imagens que vamos usar

A internet da sala pode não aguentar todo mundo baixando ao mesmo tempo, então baixe agora:

```bash
docker pull nginx:alpine
docker pull alpine:3.20
docker pull python:3.12-slim
docker pull postgres:16
```

### 4. Clone este repositório

```bash
git clone https://github.com/PedroHeitor12567/minicurso-docker.git
cd minicurso-docker
```

Não tem Git? Baixe o `.zip` pelo botão **Code → Download ZIP** e extraia.

---

## Problemas comuns

- **`permission denied` ao rodar `docker` no Linux:** o serviço não está ativo ou seu usuário não tem permissão. Veja `sudo systemctl status docker`.
- **`Cannot connect to the Docker daemon`:** o Docker Desktop não está aberto. Abra e espere ele iniciar.
- **`port is already allocated` / porta já em uso:** sobrou um container de uma etapa anterior (as etapas 02 e 04 usam a 8000; a 01 e o desafio usam a 8080). Rode `docker ps`, pare o que sobrou com `docker stop <nome>`, ou troque a porta do host, por exemplo `-p 8081:80` em vez de `-p 8080:80`.

## Atenção: comandos que apagam coisas

`docker rm`, `docker volume rm`, `docker volume prune`, `docker system prune` e `docker compose down -v` removem recursos e **podem apagar dados**. Sempre leia o comando antes de apertar Enter.

## Limpeza ao final do curso

```bash
docker ps -a                 # confira o que sobrou
docker compose down -v       # dentro de 04-lab-compose/ (apaga os dados do lab)
docker volume ls
docker network ls
```
