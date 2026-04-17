"""
Módulo de testes da API.

Utiliza TestClient do FastAPI para simular requisições HTTP.
Os testes garantem que os endpoints funcionam corretamente,
validando comportamento esperado e tratamento de erros.

Cobertura:
- Criação de livros
- Busca com filtros
- Validação de erros (400 e 404)
"""

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_criar_livro_sucesso():
    """Testa criação de livro com dados válidos"""
    response = client.post("/livros", json={
        "titulo": "Python Avançado",
        "autor": "Murilo",
        "data_publicacao": "2024-01-01",
        "resumo": "Livro sobre Python"
    })

    assert response.status_code == 200
    data = response.json()

    assert data["titulo"] == "Python Avançado"
    assert "id" in data


def test_criar_livro_sem_campo():
    """Testa erro ao criar livro com dados incompletos"""
    response = client.post("/livros", json={
        "titulo": "Livro incompleto"
    })

    assert response.status_code == 422  # erro de validação do Pydantic


def test_buscar_livro_por_autor():
    """Testa busca de livros por autor"""
    # cria antes
    client.post("/livros", json={
        "titulo": "Livro Teste",
        "autor": "Autor Teste",
        "data_publicacao": "2024-01-01",
        "resumo": "Teste"
    })

    response = client.get("/livros?autor=Autor Teste")

    assert response.status_code == 200
    assert len(response.json()) > 0


def test_buscar_livro_nao_encontrado():
    """Deve retornar 404 quando não há resultados"""
    response = client.get("/livros?autor=AutorInexistente123")

    assert response.status_code == 404


def test_busca_case_insensitive():
    """Busca deve funcionar independente de maiúsculas/minúsculas"""
    client.post("/livros", json={
        "titulo": "Python Master",
        "autor": "Carlos",
        "data_publicacao": "2024-01-01",
        "resumo": "Teste"
    })

    response = client.get("/livros?titulo=python")

    assert response.status_code == 200
    assert len(response.json()) > 0


def test_multiplos_livros():
    """Testa retorno de múltiplos registros"""
    client.post("/livros", json={
        "titulo": "Livro A",
        "autor": "Autor X",
        "data_publicacao": "2024-01-01",
        "resumo": "A"
    })

    client.post("/livros", json={
        "titulo": "Livro B",
        "autor": "Autor X",
        "data_publicacao": "2024-01-01",
        "resumo": "B"
    })

    response = client.get("/livros?autor=Autor X")

    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_buscar_livro_com_ambos_parametros():
    """Deve retornar 400 se titulo e autor forem enviados juntos"""
    response = client.get("/livros?titulo=Python&autor=Murilo")

    assert response.status_code == 400
    assert "OU" in response.json()["detail"]