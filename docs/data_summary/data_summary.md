# Data Summary Report  - Painel de Natalidade entre Mães Adolescentes no Brasil

## Fonte de Dados - API

| FONTE | TIPO | ENDPOINT | OBJETIVO | 
| --- | --- | --- | --- |
| Agregados do IBGE (SIDRA) | JSON via API | https://servicodados.ibge.gov.br/api/v3/agregados/8174/periodos/2023/variaveis/9433?localidades=N3[all]&classificacao=58[1142,1143] | 27 UFs, grupos de idades, quantidade de casos |

* **PARÂMETROS** : 
* agregados/8174: Tabela 8174 (Número de nascidos vivos de mães adolescentes por 1.000 mulheres).
* periodos/2023: Dados referente ao ano de 2023
* variaveis/9433: Número de nascidos vivos de mães adolescentes (unidade: pessoas).
* localidades=N3[all] (todas as UFs)
* classificacao=58: O parâmetro 58 isola a dimensão 'Grupos de Idade':
  * 1142: Mães de 10 a 14 anos.
  * 1143: Mães de 15 a 19 anos.


## Fonte de Dados -  Web Scpraing da SCP

| ITEM | VALOR |
| ---  | --- |
| Fonte | Portal SCP - https://www.scp.org.br/gravidez-na-adolescencia-um-desafio-de-saude-publica-que-exige-o-olhar-atento-da-pediatria/ |
| Seções | Home - Noticias 2026 |
| Tipo | Página HTML (Não estruturado - Legível para humanos) |
| Coleta | Localizado em `src/coleta_web_scp.py`, usando Requests e BeautifulSoup |
| Saída | Localizado em  `data/processed/noticias_gravidez_adolescente.txt` |

### **Observações - Robots.TXT** 

Não fiz inserção de leitura do robots.txt com urllib.robotparser, na página não havia qualquer impedimento, para web scraping.

Resposta do ROBOTS.TXT:

START YOAST BLOCK
User-agent: *

Disallow:


### **Observações - Licença** 

Procurei a página sobre a licença e termos, porém, não encontrei, então entrei em contato com os responsavéis, para pedir a permissão do uso dos dados da notícia.
Foi retornado que estava apta para usar os dados no projeto, porém, com a condição de citação da fonte.

## Fonte de Dados — Web scraping da UNFPA

| ITEM | VALOR |
| --- | --- |
| Fonte | [Portal UNFPA — Prevenção da gravidez na adolescência](https://brazil.unfpa.org/pt-br/preven%C3%A7%C3%A3o-da-gravidez-na-adolesc%C3%AAncia) |
| Tipo | Página HTML (Não estruturado - Legível para humanos)  |
| Permissão | `robots.txt` permite a seção (verificado com `urllib.robotparser`)
| Coleta | Localizado em `src/coleta_web2_unfpa.py`, usando Requests e BeautifulSoup |
| Saída | Localizado em `data/processed/texto_unfpa.txt` |
| Imagens coletadas | `data/processed/imagens/` |

### **Observações — Licença e Termos de Uso**

Consultei no portal, a sessão com os termos de uso dos dados, informa que, para um trabalho acadêmico sem finalidade comercial, pode usar pequenos trechos, desde que identifique a UNFPA como fonte e inclua o link do artigo.



## Fonte de Dados - CSV (Via uploader do Streamlit)

Para leitura dos dados csv, é chamada a função na pasta src/analise_csv_uploader. 
No app do Streamlit, temos a função de mesclar os dados (também na pasta src/analise_csv_uploader).
Como não tenho a informação de qual dado será acrescentado na página, para dados textuais temos a opção de visualizar e mesclar os dados, e para dados númericos, inclui a opção de gráfico para visualização.

| ITEM | VALOR |
| ---  | --- |
| Origem | CSV enviado pelo próprio usuário via st.file_uploader |
| Tipo | Estruturado (CSV), entrada NÃO CONFIÁVEL |
| Validação | `src/analise_csv_uploader.py`, função `ler_csv()` — devolve (DataFrame, erro) |
| Codificações aceitas | utf-8-sig - utf-8 - latin-1 (dentro da função `ler_csv()`) |
| Procedência | As frases mescladas recebem a origem 'coleta' ou 'enviado' |


## API do Projeto - JSON (Com FASTAPI)

A API oferece a mesma informação para outros programas, em JSON. Um programa que quisesse os dados que alimentam o programa, sem raspar o painel consegue chamar a API diretamente.

| Item | Valor |
| --- | --- |
| Código | `api/main.py` (FastAPI), com as rotas em `api/rotas/` (`natalidade`, `observacoes`, `analise`) |
| Como roda | À parte, na máquina de quem a usa: `python -m uvicorn api.main:app` (sem `--reload`, para não recarregar o modelo a cada arquivo salvo) |
| De onde lê | `/natalidade` usa a função `obter_dados` (`src/coleta_api_ibge.py`); `/observacoes` lê `data/observacoes/observacoes.json`; `/processar_texto` usa o modelo local. A API não coleta nada da internet |
| Formato | JSON. `/natalidade` e `/observacoes` devolvem um envelope com `fonte`, `linhas` e `dados`. `/processar_texto` devolve o resultado direto |
| Documentação | Gerada pelo próprio código: `/docs` (interativa) e `/redoc`, com o esquema em `/openapi.json` |
| Fonte nos dados | Cada resposta de `/natalidade` e `/observacoes` traz o campo `fonte`. A licença dos dados do IBGE não foi conferida neste resumo |

### As rotas da API (GET)

| Rota | Parâmetros | Responde |
| --- | --- | --- |
| `GET /` | — | Mensagem, endereço da documentação, `/natalidade` e `/processar_texto` (200) |
| `GET /natalidade` | Consulta: `limite` (1 a 27, padrão 27) | As UFs com nascidos vivos de mães de 10 a 14 e de 15 a 19 anos, 2023 (200, 503) |
| `GET /natalidade/{uf}` | Caminho: `uf` (nome de uma das 27 UFs) | A linha de uma UF (200, 404, 422, 503) |
| `GET /observacoes` | Consulta: `uf` (uma UF ou `Todas`), `limite` (1 a 100, padrão 20) | As observações, da mais recente para a mais antiga (200, 422) |


**Decisões registradas**

* O nome da UF vai no caminho (`/natalidade/{uf}`), porque identifica o recurso. O limite e o filtro por UF ficam na consulta.
* Um nome de UF que não existe é recusado com 422, pois o campo aceita só as 27 UFs. O 404 aparece só quando a UF é válida, mas não tem dado na coleta atual.
* Erros seguem o mesmo formato, `{"detail": "..."}`. Um erro inesperado responde 500 com um código, que também aparece no terminal da API para facilitar a busca.

## Fonte de Dados - Observações (POST da API)

Esta é a primeira fonte que chega ao projeto em vez de ser coletada por ele, pessoas enviam observações pelo painel ou diretamente pela API, em `POST /observacoes`. Como o conteúdo vem de fora, a API confere tudo antes de gravar, e o painel não escreve no arquivo.

| ITEM | VALOR |
| --- | --- |
| Origem | Usuários enviam uma observação por `POST /observacoes` (API ou painel) |
| Tipo | JSON, entrada NÃO CONFIÁVEL |
| Validação | UF entre as 27; texto de 5 a 500 caracteres; nenhum campo a mais (422) |
| Repetição | Mesma UF e mesmo texto em menos de 10 minutos é recusada (409) |
| Gravação | `src/observacoes.py`, em `data/observacoes/observacoes.json` |
| Privacidade | A pasta está no `.gitignore`; o painel avisa para não escrever dados pessoais |
| Campos gravados | `id` (sequencial), `recebido_em` (data e hora do servidor), `uf`, `texto` |
| Quem grava | Só a API (`src/observacoes.py`), depois de validar. O painel envia o pedido e não escreve no arquivo |
| Consulta | `GET /observacoes?uf=&limite=`, da mais recente para a mais antiga; `limite` de 1 a 100 (padrão 20) |
| Minimização (LGPD) | O modelo aceita só `uf` e `texto`. Um envio com `nome` ou `telefone` é recusado com 422 (`extra="forbid"`). Sem essa configuração, o Pydantic descartaria o campo em silêncio e responderia 200, e quem enviou acreditaria que foi gravado |
| Sem identificação de quem envia | A API não grava IP nem usuário no arquivo |
| Licença / Termos | Conteúdo de quem envia, não verificado pelo projeto |

## Fonte de Dados - Banco de provas do classificador

| ITEM | VALOR |
| --- | --- |
| Origem | 30 frases fictícias, escritas com auxílio de IA, cada uma com a categoria anotada |
| Tipo | Estruturado (CSV) |
| Arquivo | `data/analisador/banco_de_provas.csv` |
| Distribuição | 5 frases por categoria (6 categorias) |
| Uso | Comparar os modelos candidatos (`src/bancada.py`) |
| Saída | `data/analisador/avaliacao.json` |
| Limitação | Amostra pequena, sem textos reais |

## Classificador de textos (POST /processar_texto)

O classificador recebe um texto sobre gravidez na adolescência e sugere o tema (educação, saúde, assistência social, violência, política pública ou outro), como apoio à leitura. O modelo roda no computador local, e o texto não sai para a internet. A sugestão deve ser conferida por uma pessoa antes de ser usada.

| ITEM | VALOR |
| --- | --- |
| Entrada | `texto`, de 5 a 2000 caracteres; `tipo_analise` opcional, que só aceita `classificacao`; nenhum outro campo (422) |
| Saída | `tipo_analise`, `texto`, `categoria_sugerida` (educacao, saude, assistencia_social, violencia, politica_publica ou outro), `confianca` (0 a 1, nota da categoria sugerida), `probabilidades` (nota de cada categoria), `motor` e `aviso` |
| Erros | 200; 422 (pedido fora do formato); 503 (modelo não carregado). Se o modelo não carregar, a API sobe mesmo assim e só esta rota responde 503 |
| Motor | Modelo `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7` (licença MIT), no computador local|
| Execução | CPU, sem GPU, `float32`, com a API lendo o modelo só do computador (`local_files_only`). Pesos de cerca de 1,1 GB; carga de cerca de 8,5 s |
| Desempenho medido | 21 acertos em 30 frases do banco de provas (70%). Por categoria: educação 5/5, saúde 5/5, política pública 4/5, assistência social 3/5, violência 2/5 e outro 2/5. Tempo mediano de 0,28 s por texto, na CPU |
| Limitação de uso | A sugestão pode estar errada, principalmente em `violencia` e `outro`. A `confianca` é a nota do modelo, não a chance de acerto |

# Estrutura Inicial - Dados API

A função de coletar dados da API do IBGE (`obter_dados`, em `src/coleta_api_ibge.py`) recebe os dados na estrutura JSON (semiestruturados) e salva a cópia bruta em `data/raw/natalidade_bruto.json`.

Variável (nome)| Tipo | Objetivo
--- | --- | --- |
classificacoes.nome|String|Nome da categoria analisada (Grupo de idade)
classificacoes.categoria|Dicionário|Código numérico que indica o grupo da faixa étaria
series|Lista (Array)|Lista que armazena os dados estatísticos detalhados de cada localidade.
localidade.id|String|Número oficial de identificação da UF (Fornecido pelo IBGE)
localidade.nivel.id|String|Código interno que define o nível territorial do dado
localidade.nivel.nome|String|Descrição por extenso do nível geográfico (Unidade da Federação)
localidade.nome|String|Nome  da UF 
serie|Dicionário|Estrutura chave-valor que armazena o ano e o seu respectivo dado.
serie.'2023'|String|Quantidade de casos daquela categoria no ano referenciado.

# Estrutura final - Dados API

Após a coleta pela função de coleta, os dados passam pela função processar dados, onde é retornado em uma lista de dicionários, as variáveis principais a serem usadas, em seguinda transformando as variáveis, o id das UF , e a responsável pela quantidade de nascidos, de string para inteiro.
No arquivo `comum.py`, os dados retornados pela função `obter_dados` são transformados em DataFrame, para aplicação no Streamlit, com as colunas calculadas `regiao` e `total_nascidos`.

| Variável (nome) | Tipo | Objetivo |
| --- | --- | --- |
| id | Inteiro | Número oficial de identificação da UF (Fornecido pelo IBGE) |
| uf | String | Nome da UF |
| faixa_10_a_14 | Inteiro | Quantidade de casos da faixa étaria (10 a 14 anos) |
| faixa_15_a_19 | Inteiro| Quantidade de casos da faixa étaria (15 a 19 anos)  |
| Região | String | Região da UF |
| Total de Nascidos | Inteiro | Soma total dos dois grupos de faixa étaria (Por UF) |

**Totais de 2023 na coleta:** 27 UFs; 13.939 nascidos vivos de mães de 10 a 14 anos e 289.340 de mães de 15 a 19 anos.


# Estrutura final - Dados WebScraping SCP

| Coluna | Tipo | Objetivo |
| --- | --- | --- |
|  0 | String | Frases da notícia |

**Qualidade e observações:**
* Conteúdo jornalístico e público, usado com autorização dos responsáveis e citação da fonte. Cita o nome de uma pessoa em declaração pública, não há dado pessoal sensível.
* A estrutura da página é escolha do dono do site e pode mudar sem aviso — (esse é o motivo da coleta estar separada do app do streamlit).
* Caso a estrutura mude e o seletor quebrar, o painel continua no ar com os dados salvos da última coleta.
* Os totais de 2023 citados na notícia (289.093 e 13.932) são um pouco diferentes dos obtidos na coleta do IBGE (289.340 e 13.939).

# Estrutura final - Dados WebScraping UNFPA

| Caminho | Tipo | Objetivo | 
| --- | --- | --- |
|  `data/processed/texto_unfpa.txt`  | String | Frases da notícia |
| `data/processed/imagens/*.png` | PNG | Imagens de panorama e de impactos |

 **Qualidade e observações:**
* A UNFPA cita, para 2024, 261.206 nascimentos (15 a 19 anos) e 12.004 (10 a 14 anos), com dados do Ministério da Saúde (SINASC).
* A comparação com 2023 usa fontes diferentes (SINASC/UNFPA e IBGE/SIDRA), então a variação percentual é aproximada.


# Estrutura final - CSV (Via uploader)

Não há como definir especifícamente, mas será devolvido um DataFrame.

**Observações:**
* Fontes enviadas por terceiros, não são confiáveis.

# Estrutura final - Observações (POST da API)

| Variável (nome) | Tipo | Objetivo |
| --- | --- | --- |
| id | Inteiro | Número da observação, dado pela API |
| recebido_em | String | Data e hora do recebimento (dd/mm/aaaa hh:mm) |
| uf | String | UF informada |
| texto | String | Texto da observação (5 a 500 caracteres) |

# Estrutura final - Resultado da classificação

| Variável (nome) | Tipo | Objetivo |
| --- | --- | --- |
| tipo_analise | String | Sempre "classificacao" |
| texto | String | Texto analisado |
| categoria_sugerida | String | educacao, saude, assistencia_social, violencia, politica_publica ou outro |
| confianca | Decimal (0 a 1) | Nota da categoria sugerida; não é a chance de acerto |
| probabilidades | Dicionário | Nota de cada categoria |
| motor | String | Modelo que fez a análise |
| aviso | String | Cuidado ao usar o resultado |

# Objetivo 

Optei nesse projeto, limitar os dados no ano de 2023, com intuito de podermos analisar e visualizar a distribuição com os dados mais recentes fornecidos. Escolhi soemnte essas 4 variáveis para a análise no Streamlit, pois, cheguei a uma conclusão que outras variáveis não ofereciam informações úteis para a pesquisa.
Os dados via API, nos dá informações concretas para análise explorátoria dos casos de fato.
Os dados via web scraping (portal SCP), oferece informações visando os principais pautas que se dão pelo 'problema atual' e uma visão mais ampla sobre o assunto.
Os dados via web scraping (portal UNFPA), mostram panoramas de desafios e impactos, que se sucedem pela gravidez precoce, e também valores de casos no ano de 2024, podendo fazer uma comparação em % de casos, com ano de 2023.
Dados via uploader pelo usuário, completa ambos. 
As observações enviadas à API registram relatos por UF, e o classificador sugere o tema de textos sobre o assunto, como apoio à leitura, com conferência humana.
