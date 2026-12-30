import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(arquivo, sheet_name="Valor_Total_Ano")
df = df[df["Ano atendimento"] != "TOTAL"].copy()
df["Ano atendimento"] = df["Ano atendimento"].astype(int)
df = df[df["Ano atendimento"].between(2017, 2025)]
df = df.rename(columns={
    "Ano atendimento": "ano",
    "Valor total": "valor_total"})

df = df.reset_index(drop=True)
print(df)
print(df.shape)
print(df.dtypes)

print("Valores nulos:")
print(df.isnull().sum())
print("Anos duplicados:", df["ano"].duplicated().sum())
hospitalar = pd.read_csv(
    "dados_tratados/fato_hospitalar.csv",
    sep=";",
    decimal=",")
estados = hospitalar.groupby("ano")["valor_total"].sum().reset_index()
comparacao = df.merge(
    estados,
    on="ano",
    how="outer",
    suffixes=("_anual", "_estadual"),
    validate="one_to_one"
)
comparacao["diferenca"] = (
    comparacao["valor_total_anual"] -
    comparacao["valor_total_estadual"]).round(2)
print(comparacao)       

#exporta os valores anuais tratados
df.to_csv(
    "dados_tratados/valor_total_ano.csv",
    index=False,
    sep=";",
    decimal=",",
    encoding="utf-8-sig")
print("Tabela de valores anuais exportada com sucesso!")