"""
Módulo responsável pelos schemas (validação e serialização).

Pydantic cuida da validação dos dados que entram e saem.
"""

from pydantic import BaseModel, Field, ConfigDict
from datetime import date

class LivroBase(BaseModel):
    titulo: str = Field(..., json_schema_extra={"example": "Python Avançado"}, description="Título do livro")
    autor: str = Field(..., json_schema_extra={"example": "Murilo Melo"}, description="Nome do autor")
    data_publicacao: date = Field(..., json_schema_extra={"example": "2026-04-16"}, description="Data de publicação")
    resumo: str = Field(..., json_schema_extra={"example": "Livro sobre programação em Python."}, description="Resumo do conteúdo")

class LivroCreate(LivroBase):
    class Config:
        json_schema_extra = {
            "example": {
                "titulo": "Python Avançado",
                "autor": "Murilo Melo",
                "data_publicacao": "2026-04-16",
                "resumo": "Livro sobre programação em Python."
            }
        }

class Livro(LivroBase):
    id: int

    model_config = ConfigDict(from_attributes=True)