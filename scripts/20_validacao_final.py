import pandas as pd

# Tabelas, quantidade esperada e chaves
tabelas = {
    "fato_hospitalar_integrado": (243, ["uf", "ano"]),
    "fato_cid10_integrado": (2898, ["chave_cid", "ano"]),
    "procedimentos_valor_ano": (
        16065, ["codigo_procedimento", "ano"]
    ),
    "internacoes_mensais": (108, ["data"]),
    "carater_atendimento_ano": (
        54, ["carater_atendimento", "ano"]
    ),
    "complexidade_ano": (18, ["complexidade", "ano"]),
    "internacoes_faixa_etaria_ano": (
        117, ["faixa_etaria", "ano"]
    ),
    "internacoes_sexo_ano": (27, ["sexo", "ano"]),
    "dim_ano": (9, ["ano"]),
    "dim_uf": (27, ["uf"]),
    "dim_cid10": (322, ["chave_cid"]),
    "dim_procedimento": (1785, ["codigo_procedimento"]),
    "dim_faixa_etaria": (13, ["faixa_etaria"])}

for nome, (quantidade, chaves) in tabelas.items():

    df = pd.read_csv(
        f"dados_tratados/{nome}.csv",
        sep=";",
        decimal=",",
        dtype={"codigo_procedimento": str}
    )

    assert len(df) == quantidade, f"Quantidade incorreta: {nome}"
    assert not df[chaves].isnull().any().any(), f"Chave nula: {nome}"
    assert not df.duplicated(subset=chaves).any(), f"Duplicidade: {nome}"
    if "ano" in df.columns:
        assert set(df["ano"]) == set(range(2017, 2026))

    print(f"OK - {nome}: {len(df)} registros")

print("\nTodas as tabelas passaram na validação!")