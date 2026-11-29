from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


ufs = Literal[
    'Acre',
    'Alagoas',
    'Amapá',
    'Amazonas',
    'Bahia',
    'Ceará',
    'Distrito Federal',
    'Espírito Santo',
    'Goiás',
    'Maranhão',
    'Mato Grosso',
    'Mato Grosso do Sul',
    'Minas Gerais',
    'Pará',
    'Paraíba',
    'Paraná',
    'Pernambuco',
    'Piauí',
    'Rio de Janeiro',
    'Rio Grande do Norte',
    'Rio Grande do Sul',
    'Rondônia',
    'Roraima',
    'Santa Catarina',
    'São Paulo',
    'Sergipe',
    'Tocantins'
]

filtro_uf = Literal['Todas', ufs]

# As mesmas categorias de src/bancada.py
Categoria = Literal['educacao', 'saude', 'assistencia_social', 'violencia', 'politica_publica', 'outro']


# ---------------------------------------------------------------- /observacoes - POST

class NovaObservacao(BaseModel):


    model_config = ConfigDict(
        extra='forbid',
        str_strip_whitespace=True,
        json_schema_extra={
            'examples': [{'uf': 'Amazonas', 'texto': 'Ampliar as ações de prevenção para adolescentes...'}]
        }
    )

    uf: ufs 
    texto: str = Field(
        min_length=5,
        max_length=500,
        description='A observação, de 5 a 500 caracteres. Não escreva dados pessoais (nomes, telefones, entre outros)'
    )


# ---------------------------------------------------------------- /processar_texto - POST

class PedidoAnalise(BaseModel):

    model_config = ConfigDict(
        extra='forbid',
        str_strip_whitespace=True,
        json_schema_extra={
            'examples': [{'texto': 'O posto de saúde do bairro está sem preservativos há dois meses.',
                          'tipo_analise': 'classificacao'}]
        }
    )

    texto: str = Field(
        min_length=5,
        max_length=2000,
        description='Texto a classificar, de 5 a 2000 caracteres. Não escreva dados pessoais.'
    )

    tipo_analise: Literal['classificacao'] = Field(
        'classificacao', description='A análise pedida. Nesta versão: só classificacao.'
    )
