import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(
    arquivo,
    sheet_name="Obitos_CID10_Ano"
)
df = df.rename(columns={
    "Lista Morb CID-10": "causa_original"})

df = df[df["causa_original"] != "TOTAL"].copy()
anos = list(range(2017, 2026))
df = df[["causa_original"] + anos]
df["causa_original"] = df["causa_original"].str.strip()
df["nivel"] = (
    df["causa_original"]
    .str.extract(r"^(\.*)", expand=False)
    .str.len() // 2)

df["descricao"] = (
    df["causa_original"].str.lstrip(".").str.strip()
)

df["capitulo"] = df["descricao"].where(
    df["nivel"] == 0
).ffill()

df["grupo"] = df["descricao"].where(
    df["nivel"] == 1)

df["grupo"] = df.groupby("capitulo")["grupo"].ffill()

df["subgrupo"] = df["descricao"].where(
    df["nivel"] == 2)
df["eh_folha"] = (
    df["nivel"].shift(-1).fillna(-1) <= df["nivel"])

capitulos_controle = df[df["nivel"] == 0][
    ["capitulo"] + anos
].copy()

df = df[df["eh_folha"]].copy()

df["chave_cid"] = df[
    ["capitulo", "grupo", "subgrupo"]
].apply(
    lambda linha: " | ".join(linha.dropna()),
    axis=1)

df = df.rename(columns={"descricao": "causa"})
df = df.melt(
    id_vars=[
        "chave_cid",
        "capitulo",
        "grupo",
        "subgrupo",
        "causa"
    ],
    value_vars=anos,
    var_name="ano",
    value_name="obitos")

df["ano"] = df["ano"].astype(int)
print(df.head(10))
print(df.shape)
print(df.dtypes)
print("Categorias finais:",
      df["chave_cid"].nunique())

df["traco_origem"] = df["obitos"] == "-"

df["obitos"] = pd.to_numeric(
    df["obitos"],
    errors="coerce"
).astype("Int64")

print("Traços encontrados:", df["traco_origem"].sum())
print("Valores nulos:")
print(df.isnull().sum())
print("Chaves duplicadas:",
      df.duplicated(subset=["chave_cid", "ano"]).sum())
print(df.dtypes)      

# Transformar a tabela de controle
controle = capitulos_controle.melt(
    id_vars=["capitulo"],
    var_name="ano",
    value_name="obitos_capitulo")

controle["ano"] = controle["ano"].astype(int)

controle["obitos_capitulo"] = pd.to_numeric(
    controle["obitos_capitulo"],
    errors="coerce")

# somar os óbitos das categorias finais
soma_obitos = df.groupby(
    ["capitulo", "ano"],
    as_index=False
)["obitos"].sum(min_count=1)

comparacao = controle.merge(
    soma_obitos,
    on=["capitulo", "ano"],
    how="outer",
    validate="one_to_one")

comparacao["diferenca"] = (
    comparacao["obitos_capitulo"] -
    comparacao["obitos"])

print("Combinações de capítulo e ano:", len(comparacao))
print("Ambos sem valor:",
      (comparacao["obitos_capitulo"].isna() &
       comparacao["obitos"].isna()).sum())
print("Apenas um lado sem valor:",
      (comparacao["obitos_capitulo"].isna() !=
       comparacao["obitos"].isna()).sum())
print("Divergências:",
      comparacao["diferenca"].dropna().ne(0).sum())
print(comparacao.head(10))

hospitalar = pd.read_csv(
    "dados_tratados/fato_hospitalar.csv",
    sep=";",
    decimal=",")

#somar os óbitos da produção hospitalar
obitos_producao = hospitalar.groupby(
    "ano",
    as_index=False
)["obitos"].sum()

#somar os óbitos por CID-10
obitos_cid = df.groupby(
    "ano",
    as_index=False
)["obitos"].sum(min_count=1)

comparacao_anual = obitos_producao.merge(
    obitos_cid,
    on="ano",
    suffixes=("_producao", "_cid"))

comparacao_anual["diferenca"] = (
    comparacao_anual["obitos_producao"] -
    comparacao_anual["obitos_cid"])

print(comparacao_anual)
print("Total de óbitos da produção:",
      hospitalar["obitos"].sum())
print("Total de óbitos por CID:",
      df["obitos"].sum())
print("Diferença acumulada:",
      comparacao_anual["diferenca"].sum())

# Exporta
df.to_csv(
    "dados_tratados/obitos_cid10_ano.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig")
print("Tabela de óbitos por CID-10 exportada com sucesso!")      