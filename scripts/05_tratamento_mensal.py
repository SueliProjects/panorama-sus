import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(arquivo, sheet_name="Internacoes_Mes_Ano")
print(df.head(15))
print(df.shape)
print(df.dtypes)
# vai verificar exemplos de datas incorretas
print(df.iloc[50:65])   

# padroniza nomes das colunas
df = df.rename(columns={
    "Ano/mês atendimento": "periodo",
    "Internações": "internacoes"})

df["ano"] = pd.to_numeric(df["periodo"], errors="coerce")
df["ano"] = df["ano"].where(
    df["ano"].between(2017, 2026))
df["ano"] = df["ano"].ffill()
print(df.iloc[50:65]) 

meses = {
    "janeiro": 1,
    "fevereiro": 2,
    "março": 3,
    "abril": 4,
    "maio": 5,
    "junho": 6,
    "julho": 7,
    "agosto": 8,
    "setembro": 9,
    "outubro": 10,
    "novembro": 11,
    "dezembro": 12
}
def identificar_mes(valor):
    if hasattr(valor, "month"):
        return valor.month

    if isinstance(valor, str):
        nome = valor.split("/")[0]
        nome = nome.replace(".", "").strip().lower()
        return meses.get(nome)

    return None
df["mes"] = df["periodo"].apply(identificar_mes)
print(df.head(15))
print(df.iloc[50:65])

df = df[df["mes"].notna()].copy()
df = df[df["ano"].between(2017, 2025)].copy()
df["ano"] = df["ano"].astype(int)
df["mes"] = df["mes"].astype(int)

#data correta
df["data"] = pd.to_datetime({
    "year": df["ano"],
    "month": df["mes"],
    "day": 1})
#organizar as colunas
df = df[["data", "ano", "mes", "internacoes"]]
df = df.sort_values("data").reset_index(drop=True)
print(df)
print(df.shape)

#verifica valores nulos e datas duplicadas
print("Valores nulos:")
print(df.isnull().sum())
print("Datas duplicadas:", df["data"].duplicated().sum())
print("Meses por ano:")
print(df.groupby("ano")["mes"].nunique())
anual = pd.read_csv(
    "dados_tratados/internacoes_ano.csv",
    sep=";")
mensal = df.groupby("ano")["internacoes"].sum().reset_index()
comparacao = anual.merge(
    mensal,
    on="ano",
    how="outer",
    suffixes=("_anual", "_mensal"),
    validate="one_to_one")
comparacao["diferenca"] = (
    comparacao["internacoes_anual"] -
    comparacao["internacoes_mensal"])
print(comparacao)

#exporta a tabela mensal tratada
df.to_csv(
    "dados_tratados/internacoes_mensais.csv",
    index=False,
    sep=";",
    encoding="utf-8-sig")
print("Tabela mensal exportada com sucesso!")