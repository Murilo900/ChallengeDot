# API Biblioteca Virtual (Questão 1)

## Descrição

Esta API foi desenvolvida utilizando FastAPI com o objetivo de gerenciar uma biblioteca virtual, permitindo:

- Cadastro de livros
- Consulta de livros por **título ou autor**

A aplicação segue boas práticas de desenvolvimento backend, incluindo:
- Separação de camadas (API, CRUD, Models, Schemas)
- Validação de dados com Pydantic
- Persistência com SQLite
- Testes automatizados com Pytest

---

## Tecnologias Utilizadas

- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn
- Pytest

---

## Estrutura do Projeto

Q1 /
│
├── main.py # Endpoints da API
├── crud.py # Regras de negócio
├── models.py # Estrutura do banco
├── schema.py # Validação e contratos da API
├── database.py # Configuração do banco
├── test_main.py # Testes unitários
└── README.md # Este documento

## Resultado dos testes unitários para esse projeto

D:\code\challengedot\Q1>pytest
================================================= test session starts =================================================
platform win32 -- Python 3.11.9, pytest-8.4.1, pluggy-1.6.0
rootdir: D:\code\challengedot\Q1
plugins: anyio-4.4.0, langsmith-0.7.32, mock-3.14.1
collected 7 items

test_main.py .......                                                                                             [100%]

================================================== warnings summary ===================================================
C:\Users\muril\AppData\Local\Programs\Python\Python311\Lib\site-packages\starlette\formparsers.py:12
  C:\Users\muril\AppData\Local\Programs\Python\Python311\Lib\site-packages\starlette\formparsers.py:12: PendingDeprecationWarning: Please use `import python_multipart` instead.
    import multipart

C:\Users\muril\AppData\Local\Programs\Python\Python311\Lib\site-packages\pydantic\_internal\_config.py:323
  C:\Users\muril\AppData\Local\Programs\Python\Python311\Lib\site-packages\pydantic\_internal\_config.py:323: PydanticDeprecatedSince20: Support for class-based `config` is deprecated, use ConfigDict instead. Deprecated in Pydantic V2.0 to be removed in V3.0. See Pydantic V2 Migration Guide at https://errors.pydantic.dev/2.11/migration/
    warnings.warn(DEPRECATION_MESSAGE, DeprecationWarning)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
============================================ 7 passed, 2 warnings in 1.13s ============================================
