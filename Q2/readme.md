# Chatbot técnico em Python com LangChain (Questão 2)

Este script implementa um chatbot técnico sobre Python usando **LangChain** e um modelo da OpenAI. Ele foi pensado para responder perguntas de programação em um estilo direto, técnico e orientado a desenvolvimento.

Para evitar exposição da minha API Key para um ambiente público (Github), retirei ela do projeto, ela é necessária para rodar o script.

## O que o script faz

O arquivo [`main.py`](Q2/main.py) possui duas formas de uso:

1. **Conversa ao vivo**
   - O usuário digita qualquer dúvida sobre Python.
   - O chatbot responde em tempo real usando a cadeia do LangChain.

2. **Demo guiada**
   - O script faz uma sequência fixa de 4 perguntas técnicas sobre Python.
   - Após cada resposta, o usuário precisa pressionar Enter para seguir para a próxima etapa.

## Estrutura principal do script

- `criar_chatbot()`
  - Cria o modelo, o prompt e a chain do LangChain.

- `iniciar_conversacao()`
  - Executa o modo interativo de perguntas e respostas.

- `executar_demo_guiada()`
  - Roda a sequência fixa de 4 perguntas técnicas.

- `exibir_menu()`
  - Mostra o menu inicial e direciona para o modo escolhido.

## Exemplo das perguntas técnicas feitas por esse script

D:\code\challengedot\Q2>python main.py
Chatbot Especialista em Python
1 - Conversa ao vivo
2 - Demo guiada (Exemplos de dúvidas de Python para a Prova)
Escolha uma opção: 2

Demo guiada: conversa técnica sobre Python
Serão feitas 4 perguntas. Após cada resposta, pressione Enter para avançar.


Pergunta 1: Como criar uma lista em Python?

Chatbot (Pensando...)

🤖 Bot:
**1. Estratégia:**
Em Python, lista é um tipo nativo e você pode criá-la com colchetes `[]` ou usando `list()`. A escolha depende se você já tem elementos ou quer gerar a lista a partir de outra estrutura.

**2. Implementação:**
```python
# Lista vazia
minha_lista: list[int] = []

# Lista com valores
numeros: list[int] = [1, 2, 3, 4, 5]

# Lista com tipos mistos (permitido, mas menos recomendado)
dados: list[object] = [1, "dois", 3.0, True]

# Criando a partir de um iterável
numeros2: list[int] = list(range(5))  # [0, 1, 2, 3, 4]

# Adicionando elementos
minha_lista.append(10)
minha_lista.extend([20, 30])

print(minha_lista)  # [10, 20, 30]
print(numeros)
print(dados)
print(numeros2)
```

**3. Deep Dive Técnico (Opcional):**
- `[]` é a forma mais idiomática e rápida para criar listas literais.
- `list()` é útil quando você quer converter um iterável em lista.
- Para listas grandes, prefira list comprehensions quando estiver montando a lista a partir de uma regra. Exemplo:
```python
quadrados: list[int] = [x * x for x in range(10)]
```

Pressione Enter para continuar para a próxima pergunta...

Pergunta 2: Quando devo usar asyncio em vez de threading ou multiprocessing em Python?

Chatbot (Pensando...)

🤖 Bot:
**1. Estratégia:**
Use `asyncio` quando o gargalo for **I/O-bound** e você puder trabalhar com APIs assíncronas; use `threading` para concorrência simples em I/O bloqueante; use `multiprocessing` quando o gargalo for **CPU-bound** e você quiser contornar o GIL com múltiplos processos.

**2. Implementação:**
```python
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TaskProfile:
    """Descreve o tipo de carga e a recomendação de concorrência."""
    cpu_bound: bool
    io_bound: bool
    blocking_api: bool
    high_concurrency: bool


def recommend_concurrency(profile: TaskProfile) -> str:
    """
    Recomenda o modelo de concorrência mais adequado para o caso de uso.

    Regras:
    - CPU-bound -> multiprocessing
    - I/O-bound com APIs async -> asyncio
    - I/O-bound com APIs bloqueantes -> threading
    - Alta concorrência em I/O -> asyncio
    """
    if profile.cpu_bound:
        return "multiprocessing"

    if profile.io_bound and profile.blocking_api:
        return "threading"

    if profile.io_bound and profile.high_concurrency:
        return "asyncio"

    if profile.io_bound:
        return "asyncio"

    return "analisar caso específico"


if __name__ == "__main__":
    examples = [
        TaskProfile(cpu_bound=False, io_bound=True, blocking_api=False, high_concurrency=True),
        TaskProfile(cpu_bound=False, io_bound=True, blocking_api=True, high_concurrency=False),
        TaskProfile(cpu_bound=True, io_bound=False, blocking_api=False, high_concurrency=False),
    ]

    for example in examples:
        print(example, "->", recommend_concurrency(example))
```

**3. Deep Dive Técnico (Opcional):**
- **`asyncio`**: melhor quando você tem muitas operações esperando rede/disco e bibliotecas compatíveis com `async/await` (ex.: `aiohttp`, `asyncpg`, `FastAPI` com drivers async). Ele escala bem com muitas conexões porque roda em um único loop de eventos, com baixo overhead de threads.
- **`threading`**: útil quando você depende de bibliotecas bloqueantes e quer paralelismo de I/O sem reescrever tudo para async. Em Python, threads não aceleram CPU puro por causa do **GIL**, mas ajudam quando a thread fica esperando I/O.
- **`multiprocessing`**: escolha para processamento pesado de CPU, como compressão, parsing massivo, processamento de imagens, ML clássico, cálculos numéricos não vetorizados. Cada processo tem seu próprio interpretador e GIL, então há paralelismo real, ao custo de maior consumo de memória e comunicação entre processos.

Regra prática:
- **Muitas requisições de rede** → `asyncio`
- **Código legado/biblioteca bloqueante** → `threading`
- **Cálculo pesado** → `multiprocessing`

Se quiser, eu posso te passar uma **tabela comparativa objetiva** ou um **fluxo de decisão em árvore**.

Pressione Enter para continuar para a próxima pergunta...

Pergunta 3: Como escolher entre dataclass, TypedDict e Pydantic para modelagem de dados?

Chatbot (Pensando...)

🤖 Bot:
**1. Estratégia:**
Escolha com base em **finalidade do objeto**: `dataclass` para objetos de domínio leves e tipados em runtime mínimo, `TypedDict` para contratos de dicionário estáticos/JSON-like, e `Pydantic` para borda de sistema com **validação, parsing e coerção** de dados.

**2. Implementação:**

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import TypedDict

from pydantic import BaseModel, Field


# 1) dataclass: melhor para objetos de domínio / transporte interno
@dataclass(frozen=True, slots=True)
class UserEntity:
    """Entidade leve com baixo overhead em runtime."""
    id: int
    name: str
    email: str


# 2) TypedDict: melhor para contratos de dicts, payloads e JSON-like
class UserPayload(TypedDict):
    """Contrato estático para dicionários estruturados."""
    id: int
    name: str
    email: str


# 3) Pydantic: melhor para validação e parsing na borda da aplicação
class UserInput(BaseModel):
    """Modelo com validação, coerção e defaults."""
    id: int = Field(gt=0)
    name: str = Field(min_length=1)
    email: str


def to_entity(payload: UserInput) -> UserEntity:
    """Converte dados validados para entidade interna."""
    return UserEntity(
        id=payload.id,
        name=payload.name,
        email=payload.email,
    )


def example_usage() -> None:
    """Exemplo de uso de cada abordagem."""
    entity = UserEntity(id=1, name="Alice", email="alice@example.com")

    payload: UserPayload = {
        "id": 1,
        "name": "Alice",
        "email": "alice@example.com",
    }

    model = UserInput.model_validate(payload)
    internal_entity = to_entity(model)

    print(entity)
    print(model.model_dump())
    print(internal_entity)
```

**3. Deep Dive Técnico:**
Critério prático:

- **`dataclass`**
  - Use quando você quer um **objeto Python real**, com atributos, métodos e lógica de domínio.
  - Vantagens: simples, rápido, idiomático, pouco overhead.
  - Limitações: não valida tipos em runtime por padrão.
  - Ideal para: entidades, value objects, DTOs internos.

- **`TypedDict`**
  - Use quando o dado continua sendo um **`dict`** em runtime, mas você quer tipagem estática.
  - Vantagens: excelente para integrar com JSON, APIs, filas e estruturas de chave/valor.
  - Limitações: sem métodos, sem comportamento, sem validação em runtime.
  - Ideal para: payloads de request/response, contratos de integração, resultados de parsing parcial.

- **`Pydantic`**
  - Use quando o dado entra na aplicação e precisa ser **validado, convertido e normalizado**.
  - Vantagens: validação forte, coerção de tipos, mensagens de erro úteis, integração natural com FastAPI.
  - Limitações: mais custo em runtime que `dataclass`/`TypedDict`.
  - Ideal para: borda da API, ingestão de eventos, parsing de arquivos, ETL com dados sujos.

Regra objetiva de decisão:

- **Dados internos, confiáveis e orientados a domínio** → `dataclass`
- **Estrutura de `dict` para tipo estático** → `TypedDict`
- **Entrada externa/incerta que precisa validação** → `Pydantic`

Se quiser, eu posso te passar uma **tabela comparativa objetiva com trade-offs de performance, validação, serialização e integração com FastAPI**.

Pressione Enter para continuar para a próxima pergunta...

Pergunta 4: Quais cuidados devo ter ao tratar exceções e logs em uma API FastAPI em produção?

Chatbot (Pensando...)

🤖 Bot:
**1. Estratégia:**
Em produção, trate exceções de forma explícita e previsível: normalize erros de domínio, separe falhas esperadas de falhas inesperadas e garanta que o cliente receba mensagens seguras, enquanto os logs preservam contexto suficiente para diagnóstico. Em paralelo, padronize logs estruturados, com correlação por request, níveis corretos e sem vazar dados sensíveis.

**2. Implementação:**
```python
from __future__ import annotations

import logging
import uuid
from typing import Any, Callable

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette import status
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI()

logger = logging.getLogger("api")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)


class DomainError(Exception):
    """Erro de negócio esperado e controlado."""


class ResourceNotFoundError(DomainError):
    """Recurso não encontrado."""


def get_request_id(request: Request) -> str:
    """Retorna ou cria um identificador de correlação da requisição."""
    request_id = request.headers.get("X-Request-ID")
    return request_id or str(uuid.uuid4())


def log_exception(
    *,
    request: Request,
    exc: Exception,
    level: int = logging.ERROR,
    extra: dict[str, Any] | None = None,
) -> None:
    """Registra exceção com contexto mínimo e útil para produção."""
    payload = {
        "request_id": get_request_id(request),
        "method": request.method,
        "path": request.url.path,
        "client": request.client.host if request.client else None,
    }
    if extra:
        payload.update(extra)

    logger.log(level, "Unhandled exception", exc_info=exc, extra=payload)


@app.middleware("http")
async def request_id_middleware(request: Request, call_next: Callable) -> JSONResponse:
    """Adiciona request_id ao ciclo de vida da requisição."""
    request_id = get_request_id(request)
    request.state.request_id = request_id

    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(
    request: Request,
    exc: StarletteHTTPException,
) -> JSONResponse:
    """Padroniza erros HTTP sem vazar detalhes internos."""
    logger.info(
        "HTTP error",
        extra={
            "request_id": get_request_id(request),
            "status_code": exc.status_code,
            "path": request.url.path,
        },
    )
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.detail,
            "request_id": get_request_id(request),
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    """Retorna erro de validação com formato consistente."""
    logger.warning(
        "Validation error",
        extra={
            "request_id": get_request_id(request),
            "path": request.url.path,
            "errors": exc.errors(),
        },
    )
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": "Validation error",
            "errors": exc.errors(),
            "request_id": get_request_id(request),
        },
    )


@app.exception_handler(DomainError)
async def domain_exception_handler(
    request: Request,
    exc: DomainError,
) -> JSONResponse:
    """Converte erros de domínio em respostas controladas."""
    status_code = status.HTTP_400_BAD_REQUEST
    if isinstance(exc, ResourceNotFoundError):
        status_code = status.HTTP_404_NOT_FOUND

    logger.info(
        "Domain error",
        extra={
            "request_id": get_request_id(request),
            "path": request.url.path,
            "error_type": exc.__class__.__name__,
        },
    )

    return JSONResponse(
        status_code=status_code,
        content={
            "detail": str(exc),
            "request_id": get_request_id(request),
        },
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """Captura falhas inesperadas e evita vazamento de stack trace ao cliente."""
    log_exception(request=request, exc=exc)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "Internal server error",
            "request_id": get_request_id(request),
        },
    )
```

**3. Deep Dive Técnico (Opcional):**
Cuidados principais em produção:

- **Não use `except Exception` no fluxo normal**: reserve para o handler global final. Para regra de negócio, crie exceções próprias.
- **Separe erro esperado de inesperado**:
  - esperado: validação, not found, conflito, regra de domínio
  - inesperado: bug, indisponibilidade, falha de infraestrutura
- **Nunca exponha stack trace ao cliente**: responda com mensagem genérica no 500.
- **Logue com contexto, não com excesso**: inclua `request_id`, método, path, status e tipo do erro.
- **Não logue dados sensíveis**: senha, token, cartão, CPF, payload integral, headers de autenticação.
- **Use níveis corretos**:
  - `INFO`: eventos esperados relevantes
  - `WARNING`: validação/uso indevido
  - `ERROR`: falha tratada/inesperada com impacto
- **Padronize resposta de erro**: um contrato único facilita frontend, observabilidade e suporte.
- **Propague `request_id`**: fundamental para rastrear uma requisição entre serviços e logs.
- **Evite duplicar stack trace**: `logger.exception()` ou `exc_info=exc` apenas no ponto de captura final.
- **Considere logs estruturados em JSON** em produção, especialmente com ELK/Datadog/CloudWatch.
- **Teste handlers**: valide status code, payload de erro e ausência de vazamento de detalhes.

Se quiser, eu posso te entregar uma versão completa com:
- `structlog` ou `logging` em JSON,
- integração com Sentry,
- middleware de `request_id`,
- e testes `pytest` para os handlers.
