import pandas as pd

# Dimensão de anos
dim_ano = pd.DataFrame({
    "ano": range(2017, 2026)
})

dim_cid10 = pd.read_csv(
    "dados_tratados/fato_cid10_integrado.csv",
    sep=";",
    usecols=[
        "chave_cid",
        "capitulo",
        "grupo",
        "subgrupo",
        "causa"
    ]
).drop_duplicates()

dim_procedimento = pd.read_csv(
    "dados_tratados/procedimentos_valor_ano.csv",
    sep=";",
    dtype={"codigo_procedimento": str},
    usecols=["codigo_procedimento", "procedimento"]
).drop_duplicates()

dim_faixa_etaria = pd.DataFrame({
    "faixa_etaria": [
        "Menor 1 ano",
        "1 a 4 anos",
        "5 a 9 anos",
        "10 a 14 anos",
        "15 a 19 anos",
        "20 a 29 anos",
        "30 a 39 anos",
        "40 a 49 anos",
        "50 a 59 anos",
        "60 a 69 anos",
        "70 a 79 anos",
        "80 anos e mais",
        "Idade ignorada"
    ],
    "ordem_faixa": range(1, 14)
})

dimensoes = {
    "dim_ano": (dim_ano, "ano"),
    "dim_cid10": (dim_cid10, "chave_cid"),
    "dim_procedimento": (
        dim_procedimento, "codigo_procedimento"
    ),
    "dim_faixa_etaria": (
        dim_faixa_etaria, "faixa_etaria"
    )
}

for nome, (tabela, chave) in dimensoes.items():
    assert tabela[chave].notna().all()
    assert tabela[chave].is_unique

    tabela.to_csv(
        f"dados_tratados/{nome}.csv",
        index=False,
        sep=";",
        encoding="utf-8-sig"
    )

    print(f"{nome}: {len(tabela)} registros exportados.")