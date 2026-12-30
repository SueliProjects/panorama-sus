import pandas as pd
causas = pd.read_csv(
    "dados_tratados/causas_internacoes_ano.csv",
    sep=";",
    dtype={"internacoes": "Int64"})

obitos = pd.read_csv(
    "dados_tratados/obitos_cid10_ano.csv",
    sep=";",
    dtype={"obitos": "Int64"})

df = causas.merge(
    obitos,
    on=["chave_cid", "ano"],
    how="outer",
    suffixes=("_internacoes", "_obitos"),
    indicator="origem_registro",
    validate="one_to_one")

for coluna in ["capitulo", "grupo", "subgrupo", "causa"]:
    df[coluna] = df[
        f"{coluna}_internacoes"
    ].combine_first(
        df[f"{coluna}_obitos"]
    )
df = df[[
    "chave_cid",
    "capitulo",
    "grupo",
    "subgrupo",
    "causa",
    "ano",
    "internacoes",
    "obitos",
    "traco_origem_internacoes",
    "traco_origem_obitos",
    "origem_registro"]]

print(df.head())
print(df.shape)
print("Correspondência entre tabelas:")
print(df["origem_registro"].value_counts())
print("Total de internações:", df["internacoes"].sum())
print("Total de óbitos:", df["obitos"].sum())
print("Chaves duplicadas:",
      df.duplicated(subset=["chave_cid", "ano"]).sum())

validos = (
    df["internacoes"].notna() &
    df["obitos"].notna() &
    (df["internacoes"] > 0) &
    (df["obitos"] >= 0) &
    (df["obitos"] <= df["internacoes"])
).fillna(False)

# Calcular a taxa de mortalidade
df["taxa_mortalidade_cid"] = (
    df["obitos"] /
    df["internacoes"].where(validos) * 100
).round(2)

print("Registros com taxa calculada:", validos.sum())
print("Registros sem taxa:", (~validos).sum())
print("Óbitos superiores às internações:",
      (df["obitos"] > df["internacoes"]).sum())

print(df[[
    "causa",
    "ano",
    "internacoes",
    "obitos",
    "taxa_mortalidade_cid"]].head(15))

print("Dimensões:", df.shape)      

df.to_csv(
    "dados_tratados/fato_cid10_integrado.csv",
    index=False,
    sep=";",
    decimal=",",
    encoding="utf-8-sig")
print("Base integrada CID-10 exportada com sucesso!")