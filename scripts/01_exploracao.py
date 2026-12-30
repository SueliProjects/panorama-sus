import pandas as pd
arquivo="dados_brutos/Levantamento_Dados_SUS.xlsx"
excel=pd.ExcelFile(arquivo)
print(excel.sheet_names)

df = pd.read_excel(arquivo, sheet_name="Internacoes_Ano")
print(df.head())
print(df.shape)
print(df.dtypes)    # mostra o tipo de dado de cada coluna
