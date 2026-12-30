# Panorama do SUS | Análise de Dados Hospitalares

**Brasil · 2017–2025 · Python · SQL Server · Power BI**

Projeto de análise de dados públicos sobre a produção hospitalar do Sistema Único de Saúde (SUS). O objetivo é transformar dados dispersos em uma visão integrada sobre internações, mortalidade, infraestrutura, valores hospitalares e perfil dos atendimentos no Brasil.

O projeto percorre o fluxo completo de dados: extração, tratamento, integração, validação, modelagem relacional e construção de um dashboard interativo.

![Panorama Nacional — visão de internações, óbitos, valor hospitalar e mortalidade de 2017 a 2025](imagens/panorama_nacional.png)

*Panorama Nacional — visão consolidada de 2017 a 2025.*

## Principais indicadores

| Indicador | Resultado nacional (2017–2025) |
|---|---:|
| Internações | 111.848.212 |
| Óbitos hospitalares | 5.337.624 |
| Valor hospitalar total | R$ 173,63 bilhões |
| Taxa de mortalidade hospitalar | 4,77% |
| Média de permanência | 5,15 dias |
| Internações de urgência | 77,33% |
| Internações de alta complexidade | 7,88% |

Os indicadores representam a produção hospitalar registrada nas bases analisadas, e não o número de pessoas distintas atendidas pelo SUS.

## Perguntas de negócio

- Como o volume de internações e a mortalidade hospitalar evoluíram de 2017 a 2025?
- Como a oferta de leitos por habitante varia entre as regiões e os estados?
- Como os valores hospitalares e o valor médio por internação mudaram ao longo do período?
- Quais grupos de diagnósticos, procedimentos e perfis de atendimento concentram os maiores volumes?

## Dashboard

O relatório Power BI é dividido em quatro páginas, com identidade visual padronizada e filtros por ano.

| Página | Conteúdo |
|---|---|
| **Panorama Nacional** | Internações, óbitos, valor hospitalar, mortalidade e séries anuais e mensais. |
| **Desigualdades Regionais** | Oferta de leitos por mil habitantes, mapa por UF, internações regionais e relação entre infraestrutura e demanda. |
| **Panorama Financeiro** | Valores totais e médios, variação anual, ranking regional e cinco procedimentos com maior valor hospitalar. |
| **Perfil das Internações** | Permanência média, urgência, alta complexidade, idade, sexo, caráter do atendimento e principais capítulos da CID-10. |

Na página financeira, os gráficos históricos mantêm a série completa de 2017 a 2025 para contextualizar o ano selecionado nos demais indicadores.

### Desigualdades Regionais — 2025

![Desigualdades Regionais — mapa de leitos por habitante, internações por região, dispersão e ranking estadual](imagens/desigualdades_regionais.png)

### Panorama Financeiro — 2025

![Panorama Financeiro — valores hospitalares, séries históricas e principais procedimentos](imagens/panorama_financeiro.png)

### Perfil das Internações — 2025

![Perfil das Internações — faixa etária, sexo, caráter do atendimento e principais capítulos CID-10](imagens/perfil_internacoes.png)

As imagens são exportações estáticas do relatório. O arquivo interativo [Panorama_SUS.pbix](power_bi/Panorama_SUS.pbix) permite explorar outros anos e percorrer todos os itens dos gráficos com rolagem.


## Principais achados

- **Impacto observado em 2020:** as internações caíram 13,57% em comparação com 2019. A taxa de mortalidade hospitalar atingiu aproximadamente 6,6% em 2021, o maior valor da série.
- **Recuperação do volume de atendimento:** em 2025, foram registradas 14,55 milhões de internações, o maior volume entre os anos analisados.
- **Desigualdade de infraestrutura:** em 2025, a região Nordeste apresentava aproximadamente 1,72 leito SUS por mil habitantes, contra 1,25 no Sudeste.
- **Evolução financeira:** em 2025, o valor hospitalar total chegou a R$ 25,89 bilhões, com crescimento nominal de 9,28% em relação a 2024.
- **Perfil assistencial:** em 2025, 72,01% das internações foram classificadas como urgência e 8,97% como alta complexidade.

Os resultados descrevem diferenças e tendências observadas. Não demonstram, isoladamente, relações de causa e efeito.

## Arquitetura de dados

```mermaid
flowchart LR
    A["DATASUS / IBGE"] --> B["Excel · 18 abas"]
    B --> C["Python · tratamento e integração"]
    C --> D["Validação dos dados"]
    D --> E["SQL Server · 13 tabelas"]
    E --> F["Power BI · modelo e DAX"]
    F --> G["Dashboard · 4 páginas"]
```

### Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Excel | Consolidação das extrações públicas em 18 abas |
| Python (pandas, openpyxl) | Limpeza, padronização, integração e validação |
| SQL Server Express / SQL | Persistência, consultas, chaves e integridade relacional |
| SQLAlchemy / pyodbc | Conexão e carga de dados entre Python e SQL Server |
| Power BI Desktop / DAX | Modelo analítico, medidas, filtros e visualizações |

### Pipeline de tratamento

Os 21 scripts Python foram organizados em etapas sequenciais.

| Scripts | Etapa |
|---|---|
| 01–04 | Exploração, tratamento anual e padronização dos dados por UF |
| 05–09 | Tratamento mensal, valores, caráter de atendimento, complexidade e procedimentos |
| 10–15 | Tratamento de diagnósticos, óbitos, faixa etária, sexo, leitos e população |
| 16–18 | Integração das bases hospitalar e CID-10 e criação das dimensões |
| 19–20 | Análise exploratória e validação final |
| 21 | Carga dos dados no SQL Server |

Entre os cuidados de tratamento estão a remoção de linhas agregadas que poderiam duplicar contagens, a padronização das chaves de integração, a reconstrução das datas mensais e o tratamento de valores ausentes sem convertê-los indevidamente em zeros.

## Modelagem relacional

Modelo dimensional com cinco dimensões compartilhadas e oito tabelas de fatos, respeitando o nível de detalhe de cada extração.

| Tabela | Granularidade | Registros |
|---|---|---:|
| `fato_hospitalar_integrado` | UF e ano | 243 |
| `fato_cid10_integrado` | Categoria de diagnóstico e ano | 2.898 |
| `procedimentos_valor_ano` | Procedimento e ano | 16.065 |
| `internacoes_mensais` | Mês e ano | 108 |
| `carater_atendimento_ano` | Caráter do atendimento e ano | 54 |
| `complexidade_ano` | Complexidade e ano | 18 |
| `internacoes_faixa_etaria_ano` | Faixa etária e ano | 117 |
| `internacoes_sexo_ano` | Sexo e ano | 27 |
| `dim_ano` | Ano | 9 |
| `dim_uf` | Unidade da Federação | 27 |
| `dim_cid10` | Categoria de diagnóstico | 322 |
| `dim_procedimento` | Procedimento | 1.785 |
| `dim_faixa_etaria` | Faixa etária | 13 |

A dimensão de ano integra os diferentes recortes do modelo. A dimensão de UF está ligada à base hospitalar regional; os recortes nacionais não devem ser interpretados como se possuíssem detalhe estadual.

No Power BI, foram estabelecidos 12 relacionamentos ativos, com cardinalidade de um para muitos e filtragem das dimensões para os fatos.

## Qualidade e validação

A validação final executada em Python confirmou a quantidade de registros das 13 tabelas. No SQL Server, também foram conferidas as restrições de integridade e os totais consolidados.

| Verificação | Resultado |
|---|---|
| Tabelas validadas | 13 de 13 |
| Chaves primárias | 13 |
| Chaves estrangeiras | 12 |
| Cobertura da série mensal | 108 meses |
| Cobertura estadual e anual | 27 UFs × 9 anos |
| Séries mensal e anual de internações | Totais reconciliados |

Foram preservadas e documentadas pequenas diferenças entre os totais de produção hospitalar e recortes por CID-10, faixa etária ou sexo, sem forçar a igualdade por imputação.

## Critérios de cálculo e limitações

- **Mortalidade hospitalar:** total de óbitos dividido pelo total de internações, multiplicado por 100, evitando a média simples de taxas estaduais.
- **Permanência média:** total de dias de permanência dividido pelo total de internações.
- **Valor médio por internação:** valor hospitalar total dividido pelo número de internações.
- **Leitos por mil habitantes:** leitos SUS de dezembro divididos pela população do mesmo ano, multiplicado por mil.
- **Internações por leito:** internações anuais divididas pelo estoque de leitos em dezembro. Não equivale à taxa de ocupação hospitalar.
- **População:** as extrações utilizadas não contêm população de 2022 e 2023. Os indicadores dependentes desse denominador ficam em branco nesses anos; os demais continuam disponíveis. Não foi realizada imputação.
- **Valores financeiros:** apresentados em reais nominais, sem correção pela inflação. Não representam o orçamento total do SUS nem necessariamente o custo econômico integral dos atendimentos.
- **Diagnósticos:** os dados da CID-10 foram tratados respeitando a hierarquia das categorias, evitando somar subtotais com registros detalhados.
- **Recorte geográfico:** os indicadores hospitalares por UF se referem ao local da internação, não necessariamente ao local de residência.
- **Período:** 2017–2025. Os resultados correspondem às extrações utilizadas no projeto; revisões posteriores nas fontes podem alterar totais.

## Fontes de dados

- [DATASUS — TABNET](https://datasus.saude.gov.br/informacoes-de-saude-tabnet/): produção hospitalar (SIH/SUS), diagnósticos, procedimentos e informações de leitos.
- [IBGE — SIDRA, tabela 6579](https://sidra.ibge.gov.br/tabela/6579): população residente estimada.

## Como reproduzir localmente

Pré-requisitos: Python, SQL Server Express, driver ODBC para SQL Server e Power BI Desktop.

1. Obtenha os arquivos do projeto e mantenha a planilha de origem `Levantamento_Dados_SUS.xlsx` no caminho esperado pelos scripts.
2. Na raiz do projeto, instale as dependências Python:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Execute os scripts da pasta `scripts/` em ordem numérica, de 01 até 20, conferindo os resultados de cada etapa. Para a validação final:

   ```bash
   python scripts/20_validacao_final.py
   ```

4. Configure a conexão com o SQL Server. No ambiente original, foi utilizado o servidor `localhost\SQLEXPRESS` e o banco `Panorama_SUS`.
5. Execute o script 21 para a carga inicial, em um banco preparado para receber os dados. Confira a estrutura e as restrições com as consultas SQL do projeto. Antes de repetir uma carga em um banco existente, verifique o comportamento do script e faça um backup.
6. Abra o relatório `Panorama_SUS.pbix` no Power BI Desktop. Caso utilize outro servidor ou banco, ajuste a configuração da fonte de dados e atualize o relatório.

## Sobre o projeto

Projeto autoral de portfólio em análise de dados, desenvolvido por **Sueli Silva**, estudante de Engenharia de Software.

O objetivo é demonstrar competências em tratamento de dados, SQL, modelagem dimensional, DAX, visualização, análise de indicadores e documentação técnica, utilizando dados públicos de relevância social.
