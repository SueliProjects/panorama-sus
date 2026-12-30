import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

df = pd.read_excel(
    arquivo,
    sheet_name="Procedimentos_Valor_Ano"
)
df = df[df["Procedimento"] != "TOTAL"].copy()

anos = list(range(2017, 2026))
df = df[["Procedimento"] + anos]

df[["codigo_procedimento", "procedimento"]] = (
    df["Procedimento"].str.split(n=1, expand=True)
)
df = df.drop(columns=["Procedimento"])
df = df.melt(
    id_vars=["codigo_procedimento", "procedimento"],
    var_name="ano",
    value_name="valor_total")

df["ano"] = df["ano"].astype(int)
print(df.head(10))
print(df.shape)
print(df.dtypes)

# tenta converter os valores para números
valor_numerico = pd.to_numeric(
    df["valor_total"],
    errors="coerce")

invalidos = df[valor_numerico.isna()]
print("Quantidade de valores não convertidos:", len(invalidos))
print("Tipos de valores encontrados:")
print(invalidos["valor_total"].value_counts(dropna=False))
print("Registros por ano:")
print(invalidos.groupby("ano").size())  

#identifica registros que continham traços
df["traco_origem"] = df["valor_total"] == "-"

#converte a coluna para números
df["valor_total"] = valor_numerico
print("Tipos de dados:")
print(df.dtypes)
print("Valores nulos:")
print(df.isnull().sum())

print("Chaves duplicadas:",
      df.duplicated(
          subset=["codigo_procedimento", "ano"]
      ).sum())

print("Procedimentos distintos:",
      df["codigo_procedimento"].nunique())
anual = pd.read_csv(
    "dados_tratados/valor_total_ano.csv",
    sep=";",
    decimal=","
)
procedimentos = df.groupby("ano")["valor_total"].sum(
    min_count=1
).reset_index()

comparacao = anual.merge(
    procedimentos,
    on="ano",
    suffixes=("_anual", "_procedimentos"))
comparacao["diferenca"] = (
    comparacao["valor_total_anual"] -
    comparacao["valor_total_procedimentos"]
).round(2)
print(comparacao)       

# Exporta
df.to_csv(
    "dados_tratados/procedimentos_valor_ano.csv",
    index=False,
    sep=";",
    decimal=",",
    encoding="utf-8-sig")
print("Tabela de procedimentos exportada com sucesso!")