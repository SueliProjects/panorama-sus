import pandas as pd
arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"
df = pd.read_excel(arquivo, sheet_name="Internacoes_Ano")

# remove a linha TOTAL
df = df[df["Ano atendimento"] != "TOTAL"]
# ano para número inteiro
df["Ano atendimento"] = df["Ano atendimento"].astype(int)
#filtrar o período de análise
df = df[df["Ano atendimento"].between(2017, 2025)]
print(df)
print(df.dtypes)    

# padroniza os nomes das colunas
df = df.rename(columns={
    "Ano atendimento": "ano",
    "Internações": "internacoes"})
#reorganizar os índices
df = df.reset_index(drop=True)
#valida os dados
print(df)
print("Valores nulos:", df.isnull().sum())
print("Linhas duplicadas:", df.duplicated().sum())
print("Total de internações:", df["internacoes"].sum())

df.to_csv(
"dados_tratados/internacoes_ano.csv",
index=False,
sep=";",
encoding="utf-8-sig")
print("Tabela exportada com sucesso!")