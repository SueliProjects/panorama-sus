import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(
    arquivo,
    sheet_name="Carater_Atendimento_Ano")
df = df.rename(columns={
    "Caráter atendimento": "carater_atendimento"})
df = df[df["carater_atendimento"] != "TOTAL"]
anos = list(range(2017, 2026))

df = df[["carater_atendimento"] + anos]
df = df.melt(
    id_vars=["carater_atendimento"],
    var_name="ano",
    value_name="internacoes")

df["ano"] = df["ano"].astype(int)
print(df.head(10))
print(df.shape)
print(df.dtypes)

#valores nulos e dupli
print("Valores nulos:")
print(df.isnull().sum())
print("Chaves duplicadas:",
      df.duplicated(subset=["carater_atendimento", "ano"]).sum())

anual = pd.read_csv(
    "dados_tratados/internacoes_ano.csv",
    sep=";")
categorias = df.groupby("ano")["internacoes"].sum().reset_index()
comparacao = anual.merge(
    categorias,
    on="ano",
    suffixes=("_anual", "_categorias"))
comparacao["diferenca"] = (
    comparacao["internacoes_anual"] -
    comparacao["internacoes_categorias"])
print(comparacao)

#exportar 
df.to_csv(
    "dados_tratados/carater_atendimento_ano.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig")
print("Tabela de caráter de atendimento exportada com sucesso!")