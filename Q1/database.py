"""
Módulo responsável pela configuração do banco de dados, incluindo a conexão e criação de sessões para acesso.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = "sqlite:///./biblioteca.db"

# check_same_thread=False é necessário para múltiplas requisições
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# Classe base para os modelos
Base = declarative_base()