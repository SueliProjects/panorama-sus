import pandas as pd

# Carregar as tabelas tratadas
hospitalar = pd.read_csv(
    "dados_tratados/fato_hospitalar.csv",
    sep=";",
    decimal=",")

leitos = pd.read_csv(
    "dados_tratados/leitos_sus_uf_ano.csv",
    sep=";")

populacao = pd.read_csv(
    "dados_tratados/populacao_uf_ano.csv",
    sep=";")

# Integrar a tabela de leitos
df = hospitalar.merge(
    leitos,
    on=["uf", "ano"],
    how="left",
    validate="one_to_one")

df = df.merge(
    populacao,
    on=["uf", "ano"],
    how="left",
    validate="one_to_one"
)
df["populacao"] = df["populacao"].astype("Int64")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print("Valores nulos:")
print(df.isnull().sum())
print("Chaves duplicadas:",
      df.duplicated(subset=["uf", "ano"]).sum())
print("Total de internações:",
      df["internacoes"].sum())  

geografia = pd.DataFrame([
    ("Rondônia", "RO", "Norte"),
    ("Acre", "AC", "Norte"),
    ("Amazonas", "AM", "Norte"),
    ("Roraima", "RR", "Norte"),
    ("Pará", "PA", "Norte"),
    ("Amapá", "AP", "Norte"),
    ("Tocantins", "TO", "Norte"),
    ("Maranhão", "MA", "Nordeste"),
    ("Piauí", "PI", "Nordeste"),
    ("Ceará", "CE", "Nordeste"),
    ("Rio Grande do Norte", "RN", "Nordeste"),
    ("Paraíba", "PB", "Nordeste"),
    ("Pernambuco", "PE", "Nordeste"),
    ("Alagoas", "AL", "Nordeste"),
    ("Sergipe", "SE", "Nordeste"),
    ("Bahia", "BA", "Nordeste"),
    ("Minas Gerais", "MG", "Sudeste"),
    ("Espírito Santo", "ES", "Sudeste"),
    ("Rio de Janeiro", "RJ", "Sudeste"),
    ("São Paulo", "SP", "Sudeste"),
    ("Paraná", "PR", "Sul"),
    ("Santa Catarina", "SC", "Sul"),
    ("Rio Grande do Sul", "RS", "Sul"),
    ("Mato Grosso do Sul", "MS", "Centro-Oeste"),
    ("Mato Grosso", "MT", "Centro-Oeste"),
    ("Goiás", "GO", "Centro-Oeste"),
    ("Distrito Federal", "DF", "Centro-Oeste")
], columns=["uf", "sigla_uf", "regiao"])

df = df.merge(
    geografia,
    on="uf",
    how="left",
    validate="many_to_one")

print(df.head())
print(df.shape)
print("Valores geográficos ausentes:")
print(df[["sigla_uf", "regiao"]].isnull().sum())
print("Quantidade de UFs por região:")
print(df.groupby("regiao")["uf"].nunique())      

df["internacoes_por_mil_hab"] = (
    df["internacoes"] / df["populacao"] * 1000
).round(2)

# Leitos SUS por mil habitantes
df["leitos_por_mil_hab"] = (
    df["leitos_sus"] / df["populacao"] * 1000
).round(2)

#valor hospitalar por habitante
df["valor_por_habitante"] = (
    df["valor_total"] / df["populacao"]
).round(2)

#valor médio por internação
df["valor_medio_internacao"] = (
    df["valor_total"] / df["internacoes"]
).round(2)

df["internacoes_por_leito_dez"] = (
    df["internacoes"] / df["leitos_sus"]
).round(2)

# Visualizar os indicadores
indicadores = [
    "internacoes_por_mil_hab",
    "leitos_por_mil_hab",
    "valor_por_habitante",
    "valor_medio_internacao",
    "internacoes_por_leito_dez"]

print(df[["uf", "ano"] + indicadores].head(10))
print("Valores nulos nos indicadores:")
print(df[indicadores].isnull().sum())
print("Dimensões:", df.shape)


df.to_csv(
    "dados_tratados/fato_hospitalar_integrado.csv",
    index=False,
    sep=";",
    decimal=",",
    encoding="utf-8-sig")
geografia.to_csv(
    "dados_tratados/dim_uf.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig")
print("Base hospitalar integrada exportada com sucesso!")
print("Dimensão geográfica exportada com sucesso!")