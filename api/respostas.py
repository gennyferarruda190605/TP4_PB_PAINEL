from typing import Literal
from pydantic import BaseModel, Field
from api.modelos import Categoria, ufs


# ---------------------------------------------------------------- / - GET

class Apresentacao(BaseModel):
    mensagem: str
    documentacao: str
    dados: str
    analise: str


# ---------------------------------------------------------------- /natalidade - GET

class LinhasNatalidade(BaseModel):
    id: int
    uf: ufs
    faixa_10_a_14: int
    faixa_15_a_19: int


class RespostaNatalidade(BaseModel):
    fonte: str
    linhas: int
    dados: list[LinhasNatalidade]


# ---------------------------------------------------------------- /observacoes - GET | POST

class RespostaObservacao(BaseModel):
    id: int
    recebido_em: str
    uf: ufs
    texto: str


class ListaObservacoes(BaseModel):
    fonte: str
    linhas: int
    dados: list[RespostaObservacao]


# ---------------------------------------------------------------- /processar_texto - POST

class ResultadoAnalise(BaseModel):
    tipo_analise: Literal['classificacao'] = Field(description='A análise feita.')
    texto: str = Field(description='O texto analisado.')
    categoria_sugerida: Categoria = Field(description='A categoria mais provável.')
    confianca: float = Field(ge=0, le=1, description='Nota da categoria sugerida, de 0 a 1. Não é a chance de acerto.')
    probabilidades: dict[Categoria, float] = Field(description='Nota de cada categoria (somam cerca de 1).')
    motor: str = Field(description='Quem analisou: o nome do modelo no Hugging Face.')
    aviso: str = Field(description='Cuidado ao usar o resultado.')
