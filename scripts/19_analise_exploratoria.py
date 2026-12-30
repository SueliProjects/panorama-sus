import pandas as pd

hospitalar = pd.read_csv(
    "dados_tratados/fato_hospitalar_integrado.csv",
    sep=";",
    decimal=",")

cid = pd.read_csv(
    "dados_tratados/fato_cid10_integrado.csv",
    sep=";",
    decimal=",")

procedimentos = pd.read_csv(
    "dados_tratados/procedimentos_valor_ano.csv",
    sep=";",
    decimal=",")

#Evolução anual
anual = hospitalar.groupby("ano")[
    ["internacoes", "obitos", "valor_total", "leitos_sus"]
].sum()

anual["mortalidade_pct"] = (
    anual["obitos"] / anual["internacoes"] * 100)

anual["variacao_internacoes_pct"] = (
    anual["internacoes"].pct_change() * 100)

anual["valor_total_bilhoes"] = (
    anual["valor_total"] / 1_000_000_000)

print("\nEVOLUÇÃO ANUAL")
print(anual.drop(columns="valor_total").round(2).to_string())

#Desigualdades regionais em 2025
regional = hospitalar[hospitalar["ano"] == 2025].groupby(
    "regiao"
)[["internacoes", "leitos_sus", "populacao"]].sum()

regional["leitos_por_mil_hab"] = (
    regional["leitos_sus"] / regional["populacao"] * 1000)

print("\nCOMPARAÇÃO REGIONAL")
print(regional.round(2).to_string())

#Principais capítulos CID-10 por internações
causas = cid[cid["ano"] == 2025].groupby(
    "capitulo"
)["internacoes"].sum(min_count=1)

print("\nTOP 5 GRUPOS DE CAUSAS")
print(causas.nlargest(5))

ranking = procedimentos[
    procedimentos["ano"] == 2025
].nlargest(5, "valor_total")

print("\nTOP 5 PROCEDIMENTOS POR VALOR")
print(ranking[["procedimento", "valor_total"]].to_string(index=False)) 