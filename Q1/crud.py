"""
Módulo responsável pelas operações de acesso e manipulação de dados: CRUD.
Este módulo contém a lógica de interação com o banco de dados.
"""

from sqlalchemy.orm import Session
import models, schema

def criar_livro(db: Session, livro: schema.LivroCreate):
    """
    Cria um novo livro no banco de dados.

    Args:
        db (Session): Sessão ativa do banco
        livro (LivroCreate): Dados do livro a ser criado

    Returns:
        Livro: Objeto salvo com seu respectivo ID.
    """
    db_livro = models.Livro(**livro.model_dump())
    db.add(db_livro)
    db.commit()
    db.refresh(db_livro)
    return db_livro

def buscar_livros(db: Session, titulo: str = None, autor: str = None):
    """
    Busca livros no banco que correspondem com os parâmetros solicitados pela Prova (título,autor).

    Args:
        db (Session): Sessão ativa do banco
        titulo (string, opcional): Filtro por título
        autor (string, opcional): Filtro por autor

    Returns:
        list[Livro]: Lista de livros encontrados
    """
    query = db.query(models.Livro)

    if titulo:
        query = query.filter(models.Livro.titulo.contains(titulo))
    if autor:
        query = query.filter(models.Livro.autor.contains(autor))

    return query.all()