# Conversa do Projeto

Data de registro: 2026-04-06

## Objetivo do projeto

Criar uma API em Python com FastAPI para resumir videos usando IA.

## Forma de trabalho combinada

- Eu vou atuar como professor e guia.
- O usuario quer desenvolver para aprender.
- A ideia e seguir por partes, sem receber informacao demais de uma vez.
- O foco inicial e construir a base da API antes de entrar em IA, banco, upload ou processamento de video.

## Stack escolhida

- Python
- FastAPI

## Decisao pedagogica tomada

Comecar pelo basico:

1. Subir uma API minima
2. Organizar rotas
3. Criar endpoints simples
4. Depois receber JSON
5. So mais tarde avancar para video, transcricao e resumo com IA

## O que ja foi feito

### Etapa 1

Objetivo:

- Criar uma API FastAPI minima rodando localmente

Passos realizados:

- Criacao do ambiente virtual `.venv`
- Instalacao de `fastapi` e `uvicorn`
- Criacao do arquivo principal `main.py`
- Criacao da aplicacao FastAPI
- Criacao de uma rota `GET /`
- Execucao do servidor com `uvicorn main:app --reload`

Resultado:

- A API subiu corretamente
- A rota `/` funcionou
- O usuario confirmou que deu certo

### Etapa 2

Objetivo:

- Organizar melhor o projeto

Estrutura adotada:

- pasta `app`
- pasta `app/routes`
- arquivo `app/routes/home.py`

Passos realizados:

- A rota `/` foi movida para `app/routes/home.py`
- O `main.py` passou a importar esse router
- O router foi registrado com `app.include_router(...)`

Resultado:

- A rota `/` continuou funcionando

### Etapa 3

Objetivo:

- Criar uma rota de saude da API

Passos realizados:

- Criacao de `GET /health`
- Ajuste do retorno para o padrao:

```json
{"status": "ok"}
```

Resultado:

- A API passou a ter:
  - `GET /`
  - `GET /health`

### Primeira rota de dominio

Objetivo:

- Criar a primeira rota ligada ao projeto

Arquivo criado:

- `app/routes/summaries.py`

Passos realizados:

- Criacao de um `APIRouter()`
- Criacao da rota `POST /summaries`
- Registro correto do router no `main.py`

Estado atual da rota:

```python
@router.post("/summaries")
def create_summary():
    return {"message": "Summary created successfully"}
```

## Dificuldades encontradas

- Houve confusao entre:
  - importar o modulo
  - importar o objeto `router`

Esclarecimento importante:

- `include_router(...)` precisa receber o objeto `router`
- nao deve receber o modulo inteiro

Exemplo correto:

```python
from app.routes.summaries import router as summaries_router
app.include_router(summaries_router)
```

## Estado atual dos arquivos principais

### `main.py`

Atualmente deve estar conceitualmente assim:

```python
from fastapi import FastAPI
from app.routes.home import router as home_router
from app.routes.summaries import router as summaries_router

app = FastAPI()

app.include_router(home_router)
app.include_router(summaries_router)
```

### `app/routes/home.py`

Atualmente deve conter:

- rota `GET /`
- rota `GET /health`

### `app/routes/summaries.py`

Atualmente deve conter:

- rota `POST /summaries`

## Ponto exato em que paramos

O proximo passo combinado foi:

Fazer a rota `POST /summaries` receber dados JSON de verdade.

Exemplo desejado de requisicao:

```json
{
  "text": "texto de teste"
}
```

Exemplo desejado de resposta:

```json
{
  "message": "Texto recebido com sucesso",
  "text": "texto de teste"
}
```

## Proxima microetapa sugerida

Aprender a usar Pydantic para validar a entrada.

Ordem planejada:

1. Criar um modelo de entrada com um campo `text`
2. Usar esse modelo na funcao da rota
3. Ler o valor enviado no body
4. Retornar esse valor na resposta

## Instrucoes para retomada futura

Quando abrir o terminal novamente, retomar a partir deste ponto:

- manter o foco em pequenas etapas
- nao avancar ainda para banco, ffmpeg, upload de video ou IA
- continuar pelo aprendizado de `POST` com body JSON usando Pydantic

