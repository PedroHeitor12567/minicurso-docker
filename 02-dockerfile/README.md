# 02 — Criando sua imagem com Dockerfile

A pasta `app/` tem uma API pequena em Python já pronta. Ela **não roda no seu computador** se você não tiver Python e FastAPI instalados — e é exatamente esse o problema que vamos resolver.

```
02-dockerfile/
├── app/
│   ├── main.py
│   └── requirements.txt
├── Dockerfile        ← você vai completar este
├── .dockerignore     ← e este
└── solucao/          ← só se travar
```

## 1. Complete o Dockerfile

Abra o `Dockerfile` e preencha cada `TODO`. As instruções que você vai usar:

| Instrução | Para quê |
|---|---|
| `FROM` | imagem-base |
| `WORKDIR` | pasta de trabalho dentro da imagem |
| `COPY` | copia arquivos do seu computador para a imagem |
| `RUN` | executa um comando **durante o build** |
| `EXPOSE` | documenta a porta (não publica!) |
| `CMD` | comando que roda quando o container inicia |

## 2. Complete o .dockerignore

Ele diz o que **não** deve ir para a imagem. Pense: o que existe na sua pasta que a aplicação não precisa?

## 3. Construa e rode

```bash
docker build -t minha-api:1.0 .
docker run --rm -d --name minha-api -p 8000:8000 minha-api:1.0
```

Acesse <http://localhost:8000> e <http://localhost:8000/docs>.

> 🤔 **Preveja:** recarregue a página algumas vezes. O campo `container` muda? Agora pare, rode de novo e veja.

## 4. Entenda o cache

Altere a mensagem em `app/main.py` e rode o `docker build` de novo.

> 🤔 **Observe:** o `pip install` rodou de novo? Por quê não? Olhe a ordem das instruções no Dockerfile.

Agora troque a ordem (coloque o `COPY app/ .` antes do `pip install`), altere o código e faça o build de novo. O que mudou?

## Travou?

(No PowerShell: `Copy-Item solucao/Dockerfile,solucao/.dockerignore .`)

```bash
cp solucao/Dockerfile solucao/.dockerignore .
```

## ✅ Você terminou esta etapa se sabe responder

1. `EXPOSE 8000` publica a porta no seu computador?
2. Por que copiamos o `requirements.txt` **antes** do resto do código?
3. Qual a diferença entre `RUN` e `CMD`?

Ao terminar: `docker stop minha-api`
