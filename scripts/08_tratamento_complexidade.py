import pandas as pd

arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(
    arquivo,
    sheet_name="Complexidade_Ano"
)
df = df.rename(columns={
    "Complexidade": "complexidade"})
df = df[df["complexidade"] != "TOTAL"]

anos = list(range(2017, 2026))

df = df[["complexidade"] + anos]
df = df.melt(
    id_vars=["complexidade"],
    var_name="ano",
    value_name="internacoes")
df["ano"] = df["ano"].astype(int)
print(df)
print(df.shape)
print(df.dtypes)    

print("Valores nulos:")
print(df.isnull().sum())

print("Chaves duplicadas:",
      df.duplicated(subset=["complexidade", "ano"]).sum())

print("Valores nulos:")
print(df.isnull().sum())

print("Chaves duplicadas:",
      df.duplicated(subset=["complexidade", "ano"]).sum())

anual = pd.read_csv(
    "dados_tratados/internacoes_ano.csv",
    sep=";")

complexidade = df.groupby("ano")["internacoes"].sum().reset_index()

comparacao = anual.merge(
    complexidade,
    on="ano",
    suffixes=("_anual", "_complexidade"))

comparacao["diferenca"] = (
    comparacao["internacoes_anual"] -
    comparacao["internacoes_complexidade"])
print(comparacao)

# exporta
df.to_csv(
    "dados_tratados/complexidade_ano.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig")
print("Tabela de complexidade exportada com sucesso!")