import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(
    arquivo,
    sheet_name="Internacoes_Sexo_Ano"
)
df = df.rename(columns={"Sexo": "sexo"})
df = df[df["sexo"] != "TOTAL"].copy()
anos = list(range(2017, 2026))
df = df[["sexo"] + anos]
df = df.melt(
    id_vars=["sexo"],
    var_name="ano",
    value_name="internacoes")

df["ano"] = df["ano"].astype(int)
df["traco_origem"] = df["internacoes"] == "-"
df["internacoes"] = pd.to_numeric(
    df["internacoes"],
    errors="coerce"
).astype("Int64")

print(df)
print(df.shape)
print(df.dtypes)
print("Valores nulos:")
print(df.isnull().sum())
print("Chaves duplicadas:",
      df.duplicated(subset=["sexo", "ano"]).sum())

#padroniza os nomes
df["sexo"] = df["sexo"].replace({
    "Masc": "Masculino",
    "Fem": "Feminino",
    "Ign": "Ignorado"})
print(df["sexo"].unique())      

#carregar a tabela de faixa etária
faixas = pd.read_csv(
    "dados_tratados/internacoes_faixa_etaria_ano.csv",
    sep=";")

#soma internações por ano
total_faixas = faixas.groupby(
    "ano",
    as_index=False
)["internacoes"].sum(min_count=1)

total_sexo = df.groupby(
    "ano",
    as_index=False
)["internacoes"].sum(min_count=1)

comparacao = total_faixas.merge(
    total_sexo,
    on="ano",
    suffixes=("_faixa_etaria", "_sexo"))

comparacao["diferenca"] = (
    comparacao["internacoes_faixa_etaria"] -
    comparacao["internacoes_sexo"])
print(comparacao)
print("Total de internações por sexo:",
      df["internacoes"].sum()) 

# Export
df.to_csv(
    "dados_tratados/internacoes_sexo_ano.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig")
print("Tabela de internações por sexo exportada com sucesso!")      