import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

#Configura a conexão
conexao = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    r"SERVER=localhost\SQLEXPRESS;"
    "DATABASE=Panorama_SUS;"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;")

url = URL.create(
    "mssql+pyodbc",
    query={"odbc_connect": conexao})
engine = create_engine(
    url,
    fast_executemany=True)

with engine.connect() as conn:
    resultado = conn.execute(
        text("SELECT DB_NAME()")
    ).scalar()
    print("Conectado ao banco:", resultado)

from sqlalchemy import BigInteger, Numeric, NVARCHAR
from sqlalchemy import SmallInteger, Date, Boolean

tabelas = [
    "dim_ano",
    "dim_uf",
    "dim_cid10",
    "dim_procedimento",
    "dim_faixa_etaria",
    "fato_hospitalar_integrado",
    "fato_cid10_integrado",
    "procedimentos_valor_ano",
    "internacoes_mensais",
    "carater_atendimento_ano",
    "complexidade_ano",
    "internacoes_faixa_etaria_ano",
    "internacoes_sexo_ano"
]
tipos = {
    "ano": SmallInteger(),
    "mes": SmallInteger(),
    "ordem_faixa": SmallInteger(),
    "data": Date(),
    "codigo_procedimento": NVARCHAR(10),
    "internacoes": BigInteger(),
    "obitos": BigInteger(),
    "dias_permanencia": BigInteger(),
    "leitos_sus": BigInteger(),
    "populacao": BigInteger(),
    "valor_total": Numeric(19, 2),
    "taxa_mortalidade": Numeric(9, 2),
    "taxa_mortalidade_cid": Numeric(9, 2),
    "media_permanencia": Numeric(9, 2),
    "internacoes_por_mil_hab": Numeric(19, 2),
    "leitos_por_mil_hab": Numeric(19, 2),
    "valor_por_habitante": Numeric(19, 2),
    "valor_medio_internacao": Numeric(19, 2),
    "internacoes_por_leito_dez": Numeric(19, 2),
    "traco_origem": Boolean(),
    "traco_origem_internacoes": Boolean(),
    "traco_origem_obitos": Boolean()}

#importa as tabelas
with engine.begin() as conn:
    for nome in tabelas:

        df = pd.read_csv(
            f"dados_tratados/{nome}.csv",
            sep=";",
            decimal=",",
            dtype={"codigo_procedimento": str})

        if "data" in df.columns:
            df["data"] = pd.to_datetime(df["data"]).dt.date

        tipos_sql = {
            coluna: tipos.get(coluna, NVARCHAR(400))
            for coluna in df.columns}

        df.to_sql(
            name=nome,
            con=conn,
            schema="dbo",
            if_exists="fail",
            index=False,
            dtype=tipos_sql,
            chunksize=1000)

        quantidade = conn.execute(
            text(f"SELECT COUNT(*) FROM dbo.[{nome}]")
        ).scalar()
        assert quantidade == len(df)
        print(f"OK - {nome}: {quantidade} registros")
print("\nCarga concluída com sucesso!")    