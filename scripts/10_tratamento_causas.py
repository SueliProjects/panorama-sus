import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(
    arquivo,
    sheet_name="Causas_Internacoes_Ano"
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
print(df[["causa_original", "nivel"]].head(25))
print("Quantidade por nível:")
print(df["nivel"].value_counts().sort_index())
print("Dimensões:", df.shape)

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
    df["nivel"] == 2
)
df["eh_folha"] = (
    df["nivel"].shift(-1).fillna(-1) <= df["nivel"])
print(df[[
    "capitulo", "grupo", "subgrupo", "eh_folha"
]].head(20))
print("Categorias finais:", df["eh_folha"].sum())

# Guardar os capítulos para validação posterior
capitulos_controle = df[df["nivel"] == 0][
    ["capitulo"] + anos
].copy()

# Manter apenas as categorias finais
df = df[df["eh_folha"]].copy()

# Criar uma chave utilizando a hierarquia completa
df["chave_cid"] = df[
    ["capitulo", "grupo", "subgrupo"]
].apply(
    lambda linha: " | ".join(linha.dropna()),
    axis=1)

#seleciona as colunas necessárias
df = df[[
    "chave_cid",
    "capitulo",
    "grupo",
    "subgrupo",
    "descricao"
] + anos]

#renomea a descriçao
df = df.rename(columns={"descricao": "causa"})
df = df.melt(
    id_vars=[
        "chave_cid",
        "capitulo",
        "grupo",
        "subgrupo",
        "causa"],
    var_name="ano",
    value_name="internacoes")
df["ano"] = df["ano"].astype(int)
print(df.head(10))
print(df.shape)
print(df.dtypes)
df["traco_origem"] = df["internacoes"] == "-"

#converte internações para números inteiros
df["internacoes"] = pd.to_numeric(
    df["internacoes"],
    errors="coerce"
).astype("Int64")

print("Traços encontrados:", df["traco_origem"].sum())
print("Valores nulos:")
print(df.isnull().sum())
print("Chaves duplicadas:",
      df.duplicated(subset=["chave_cid", "ano"]).sum())
print(df.dtypes)

controle = capitulos_controle.melt(
    id_vars=["capitulo"],
    var_name="ano",
    value_name="internacoes_capitulo")

controle["ano"] = controle["ano"].astype(int)

controle["internacoes_capitulo"] = pd.to_numeric(
    controle["internacoes_capitulo"],
    errors="coerce")

soma_causas = df.groupby(
    ["capitulo", "ano"],
    as_index=False
)["internacoes"].sum(min_count=1)

comparacao = controle.merge(
    soma_causas,
    on=["capitulo", "ano"],
    how="outer",
    validate="one_to_one")

comparacao["diferenca"] = (
    comparacao["internacoes_capitulo"] -
    comparacao["internacoes"])

print("Combinações de capítulo e ano:", len(comparacao))
print("Comparações sem valor:",
      comparacao["diferenca"].isna().sum())
print("Divergências:",
      comparacao["diferenca"].dropna().ne(0).sum())
print(comparacao.head(10))  

# carregar a tabela anual de internações
anual = pd.read_csv(
    "dados_tratados/internacoes_ano.csv",
    sep=";"
)
causas_anuais = df.groupby(
    "ano",
    as_index=False
)["internacoes"].sum(min_count=1)

comparacao_anual = anual.merge(
    causas_anuais,
    on="ano",
    suffixes=("_producao", "_causas")
    )
comparacao_anual["diferenca"] = (
    comparacao_anual["internacoes_producao"] -
    comparacao_anual["internacoes_causas"])

print(comparacao_anual)
print("Total da produção:",
      anual["internacoes"].sum())
print("Total por causas:",
      df["internacoes"].sum())
print("Diferença acumulada:",
      comparacao_anual["diferenca"].sum())

# Exporta
df.to_csv(
    "dados_tratados/causas_internacoes_ano.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig")
print("Tabela de causas das internações exportada com sucesso!")