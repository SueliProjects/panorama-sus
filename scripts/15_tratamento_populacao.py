import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(
    arquivo,
    sheet_name="População_UF_Ano",
    header=None)

print(df.head(40))
print("Dimensões:", df.shape)
print("Colunas:", df.columns.tolist())
print(df.dtypes)

df.columns = ["uf", "populacao"]

df["ano"] = df["uf"].str.extract(
    r"^Ano\s*-\s*(\d{4})$",
    expand=False
)

df["ano"] = df["ano"].ffill()
df = df[df["populacao"].notna()].copy()
df["ano"] = df["ano"].astype(int)
df["populacao"] = df["populacao"].astype(int)
df["uf"] = df["uf"].str.strip()
df = df[["uf", "ano", "populacao"]]
df = df.reset_index(drop=True)
print(df.head(10))
print(df.shape)
print(df.dtypes)
print("Quantidade de UFs por ano:")
print(df.groupby("ano")["uf"].nunique()) 

# Validar a qualidade dos dados
print("Valores nulos:")
print(df.isnull().sum())

print("Chaves duplicadas:",
      df.duplicated(subset=["uf", "ano"]).sum())

print("Populações menores ou iguais a zero:",
      (df["populacao"] <= 0).sum())

print("População por ano:")
print(df.groupby("ano")["populacao"].sum())
hospitalar = pd.read_csv(
    "dados_tratados/fato_hospitalar.csv",
    sep=";",
    decimal=",")

# Comparar as chaves das duas tabelas
comparacao = hospitalar[["uf", "ano"]].merge(
    df[["uf", "ano"]],
    on=["uf", "ano"],
    how="outer",
    indicator=True,
    validate="one_to_one")

print("Correspondência entre tabelas:")
print(comparacao["_merge"].value_counts())

# Identificar anos sem população
ausentes = comparacao[
    comparacao["_merge"] == "left_only"]
print("Registros sem população por ano:")
print(ausentes.groupby("ano").size())

df.to_csv(
    "dados_tratados/populacao_uf_ano.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig")
print("Tabela de população exportada com sucesso!")