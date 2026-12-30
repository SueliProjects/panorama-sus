import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(arquivo, sheet_name="Internacoes_UF_Ano")
print(df.head())
print(df.shape)
print(df.columns.tolist())

df = df.rename(columns={
    "Região/Unidade da Federação": "uf"})
# mantem somente os estados e o Distrito Federal
df = df[df["uf"].str.startswith("..")].copy()
df["uf"] = df["uf"].str.replace("..", "", regex=False).str.strip()
# seleciona so as colunas necessárias
df = df[["uf"] + list(range(2017, 2026))]
print(df.head())
print(df.shape) 

df = df.melt(
    id_vars=["uf"],
    var_name="ano",
    value_name="internacoes")
df["ano"] = df["ano"].astype(int)
print(df.head(10))
print(df.shape)

print("Valores nulos:")
print(df.isnull().sum())
print("Chaves duplicadas:", df.duplicated(subset=["uf", "ano"]).sum())
print("Quantidade de UFs:", df["uf"].nunique())
print("Total de internações:", df["internacoes"].sum())
# agrupa internações por ano
print(df.groupby("ano")["internacoes"].sum())