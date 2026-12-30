import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(
    arquivo,
    sheet_name="Leitos_SUS_UF_Ano")

df = df.rename(columns={
    "Região/Unidade da Federação": "uf"})
datas = pd.to_datetime(
    df.columns[1:],
    errors="coerce")

#seleciona dezembro de cada ano
colunas_dezembro = df.columns[1:][
    (datas.month == 12) &
    (datas.year >= 2017) &
    (datas.year <= 2025)
].tolist()

print("Colunas selecionadas:")
print(colunas_dezembro)
df = df[["uf"] + colunas_dezembro]
print(df.head())
print(df.shape) 

#renomear as colunas de datas para anos
df = df.rename(columns={
    coluna: coluna.year
    for coluna in colunas_dezembro
})

controle_leitos = df[df["uf"] == "TOTAL"].copy()

df = df[df["uf"].str.startswith("..")].copy()

df["uf"] = df["uf"].str.replace(
    "..", "", regex=False
).str.strip()

df = df.melt(
    id_vars=["uf"],
    var_name="ano",
    value_name="leitos_sus")

df["ano"] = df["ano"].astype(int)
print(df.head(10))
print(df.shape)
print(df.dtypes)
print("Valores nulos:")
print(df.isnull().sum())
print("Chaves duplicadas:",
      df.duplicated(subset=["uf", "ano"]).sum())
print("Quantidade de UFs:", df["uf"].nunique())

controle_leitos = controle_leitos.melt(
    id_vars=["uf"],
    var_name="ano",
    value_name="leitos_nacional")

controle_leitos["ano"] = controle_leitos["ano"].astype(int)

# Somar os leitos das UFs
leitos_uf = df.groupby(
    "ano",
    as_index=False
)["leitos_sus"].sum()

comparacao = controle_leitos.merge(
    leitos_uf,
    on="ano")

comparacao["diferenca"] = (
    comparacao["leitos_nacional"] -
    comparacao["leitos_sus"])
print(comparacao)

# Exporta
df.to_csv(
    "dados_tratados/leitos_sus_uf_ano.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig")
print("Tabela de leitos SUS exportada com sucesso!")