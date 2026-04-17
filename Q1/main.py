"""  
Este módulo implementa a camada de API da aplicação utilizando o framework FastAPI, 
sendo responsável por expor endpoints REST para cadastro e consulta de livros.
"""

from fastapi import FastAPI, Depends, Query, Body, HTTPException
from sqlalchemy.orm import Session
import models, schema, crud
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

#Inicialização do FastAPI c/ metadados.
app = FastAPI(
    title="API Biblioteca Virtual Challenge Dot",
    description="API para gerenciamento de livros, permitindo cadastro e consulta por título ou autor.",
    version="1.0.0",
    contact={
        "name": "Murilo",
        "email": "muriloaccount@hotmail.com",
    }
)

# Carrregando sessão do SQLite
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Endpoint para cadastro de livros
@app.post(
    "/livros",
    response_model=schema.Livro,
    tags=["Livros"],
    summary="Cadastrar um novo livro",
    description="Cria um novo livro na base de dados com título, autor, data de publicação e resumo."
)

def criar_livro(
    # Recebe dados via JSON (Body), validado pelo Pydantic
    livro: schema.LivroCreate,
    db: Session = Depends(get_db)
):
    return crud.criar_livro(db, livro)

# Endpoint para consulta de livros
@app.get(
    "/livros",
    tags=["Livros"],
    summary="Buscar livros",
    description="Permite buscar livros por título ou autor",
    responses={
        200: {"description": "Retorna JSON de livros encontrados"},
        400: {"description": "Parâmetros de busca não informados"},
        404: {"description": "Nenhum livro encontrado"}
    }
)

def listar_livros(
    # Recebe parâmetros via Query
    titulo: str = Query(None, description="Filtro por título"),
    autor: str = Query(None, description="Filtro por autor"),
    db: Session = Depends(get_db)
):
    # Validação: exigências da prova
    if (titulo and autor) or (not titulo and not autor):
        raise HTTPException(
            status_code=400,
            detail="Informe apenas um parâmetro de busca: 'titulo' OU 'autor'"
        )

    livros = crud.buscar_livros(db, titulo, autor)

    # Validação: diferenciar erro de entrada (400) de ausência de dados (404)
    if not livros:
        raise HTTPException(
            status_code=404,
            detail="Nenhum livro encontrado"
        )

    return livros