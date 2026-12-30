import pandas as pd

arquivo = "dados_brutos/Levantamento_Dados_SUS.xlsx"

def tratar_uf(aba, indicador):

    df = pd.read_excel(arquivo, sheet_name=aba)

    df = df.rename(columns={
        "Região/Unidade da Federação": "uf"
    })

    df = df[df["uf"].str.startswith("..")].copy()

    df["uf"] = df["uf"].str.replace(
        "..", "", regex=False
    ).str.strip()

    df = df[["uf"] + list(range(2017, 2026))]

    df = df.melt(
        id_vars=["uf"],
        var_name="ano",
        value_name=indicador)

    df["ano"] = df["ano"].astype(int)

    return df


# Testar a função
internacoes = tratar_uf(
    "Internacoes_UF_Ano",
    "internacoes")

print(internacoes.head())
print(internacoes.shape)

valores = tratar_uf("Valor_Total_UF_Ano", "valor_total")
mortalidade = tratar_uf("Mortalidade_UF_Ano", "taxa_mortalidade")
obitos = tratar_uf("Obitos_UF_Ano", "obitos")
media = tratar_uf("Media_Permanencia_UF_Ano", "media_permanencia")
dias = tratar_uf("Dias_Permanencia_UF_Ano", "dias_permanencia")

print("Valores:", valores.shape)
print("Mortalidade:", mortalidade.shape)
print("Óbitos:", obitos.shape)
print("Média de permanência:", media.shape)
print("Dias de permanência:", dias.shape)

# Integrar as tabelas estaduais
hospitalar = internacoes.merge(
    valores, on=["uf", "ano"], how="left", validate="one_to_one")

hospitalar = hospitalar.merge(
    mortalidade, on=["uf", "ano"], how="left", validate="one_to_one")

hospitalar = hospitalar.merge(
    obitos, on=["uf", "ano"], how="left", validate="one_to_one")

hospitalar = hospitalar.merge(
    media, on=["uf", "ano"], how="left", validate="one_to_one")
hospitalar = hospitalar.merge(
    dias, on=["uf", "ano"], how="left", validate="one_to_one")
print(hospitalar.head())
print(hospitalar.shape)
print(hospitalar.columns.tolist())

#valida a integridade da tabela
print("Valores nulos:")
print(hospitalar.isnull().sum())
print("Chaves duplicadas:",
      hospitalar.duplicated(subset=["uf", "ano"]).sum())
print("Total de internações:",
      hospitalar["internacoes"].sum())
print("Total de óbitos:",
      hospitalar["obitos"].sum())

#calcula a taxa de mortalidade
hospitalar["taxa_calculada"] = (
    hospitalar["obitos"] / hospitalar["internacoes"] * 100
).round(2)

#calcula a média de permanência
hospitalar["media_calculada"] = (
    hospitalar["dias_permanencia"] / hospitalar["internacoes"]
).round(1)

#conferir divergências
print("Divergências na mortalidade:",
      (hospitalar["taxa_mortalidade"] != hospitalar["taxa_calculada"]).sum())
print("Divergências na permanência:",
      (hospitalar["media_permanencia"] != hospitalar["media_calculada"]).sum()) 


hospitalar = hospitalar.drop(
    columns=["taxa_calculada", "media_calculada"])
#exporta a tabela hospitalar
hospitalar.to_csv(
    "dados_tratados/fato_hospitalar.csv",
    index=False,
    sep=";",
    decimal=",",
    encoding="utf-8-sig")
print("Tabela hospitalar exportada com sucesso!")              