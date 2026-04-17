"""
Módulo responsável pela definição dos modelos de dados.
Aqui são definidas as tabelas do banco de dados utilizando SQLAlchemy.
"""

from sqlalchemy import Column, Integer, String, Date
from database import Base

class Livro(Base):
    __tablename__ = "livros"

    # ID único com auto incremento
    id = Column(Integer, primary_key=True, index=True)

    # Campos principais
    titulo = Column(String, index=True) # Indexando os principais campos definidos pela Prova.
    autor = Column(String, index=True)
    data_publicacao = Column(Date)
    resumo = Column(String)