import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(
    arquivo,
    sheet_name="Internacoes_Faixa_Etaria_Ano")

df = df.rename(columns={
    "Faixa Etária 1": "faixa_etaria"})

df = df[df["faixa_etaria"] != "TOTAL"].copy()
anos = list(range(2017, 2026))
df = df[["faixa_etaria"] + anos]
df = df.melt(
    id_vars=["faixa_etaria"],
    var_name="ano",
    value_name="internacoes")

df["ano"] = df["ano"].astype(int)
df["traco_origem"] = df["internacoes"] == "-"
df["internacoes"] = pd.to_numeric(
    df["internacoes"],
    errors="coerce"
).astype("Int64")

print(df.head(15))
print(df.shape)
print(df.dtypes)
print("Valores nulos:")
print(df.isnull().sum())
print("Chaves duplicadas:",
      df.duplicated(subset=["faixa_etaria", "ano"]).sum())
print("Faixas etárias:")
print(df["faixa_etaria"].unique())

#carrega internações anuais
anual = pd.read_csv(
    "dados_tratados/internacoes_ano.csv",
    sep=";")

faixas = df.groupby(
    "ano",
    as_index=False
)["internacoes"].sum(min_count=1)

comparacao = anual.merge(
    faixas,
    on="ano",
    suffixes=("_producao", "_faixa_etaria"))

comparacao["diferenca"] = (
    comparacao["internacoes_producao"] -
    comparacao["internacoes_faixa_etaria"])

print(comparacao)
print("Total por faixa etária:",
      df["internacoes"].sum())
print("Diferença acumulada:",
      comparacao["diferenca"].sum())

# Exporta
df.to_csv(
    "dados_tratados/internacoes_faixa_etaria_ano.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig")
print("Tabela de faixa etária exportada com sucesso!")