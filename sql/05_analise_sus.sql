USE Panorama_SUS;
GO

--evolução anual e variação das internações
WITH anual AS (
    SELECT
        ano,
        SUM(internacoes) AS internacoes,
        SUM(obitos) AS obitos,
        SUM(valor_total) AS valor_total
    FROM dbo.fato_hospitalar_integrado
    GROUP BY ano)
SELECT
    ano,
    internacoes,
    obitos,
    CAST(100.0 * obitos / internacoes
        AS DECIMAL(9,2)) AS mortalidade_pct,
    CAST(
        100.0 * (internacoes - LAG(internacoes) OVER (ORDER BY ano))
        / NULLIF(LAG(internacoes) OVER (ORDER BY ano), 0)
        AS DECIMAL(9,2)
    ) AS variacao_anual_pct,
    valor_total
FROM anual
ORDER BY ano;


--disponibilidade de leitos em 2025
SELECT
    u.regiao,
    SUM(f.internacoes) AS internacoes,
    SUM(f.populacao) AS populacao,
    SUM(f.leitos_sus) AS leitos,
    CAST(
        1000.0 * SUM(f.leitos_sus)
        / NULLIF(SUM(f.populacao), 0)
        AS DECIMAL(9,2)
    ) AS leitos_por_mil_hab
FROM dbo.fato_hospitalar_integrado f
INNER JOIN dbo.dim_uf u ON f.uf = u.uf
WHERE f.ano = 2025
GROUP BY u.regiao
ORDER BY leitos_por_mil_hab DESC;


--com maiores valores em 2025
SELECT TOP 5
    p.procedimento,
    f.valor_total
FROM dbo.procedimentos_valor_ano f
INNER JOIN dbo.dim_procedimento p
    ON f.codigo_procedimento = p.codigo_procedimento
WHERE f.ano = 2025
AND f.valor_total IS NOT NULL
ORDER BY f.valor_total DESC;


--principais capitulos CID-10 em 2025
SELECT TOP 5
    d.capitulo,
    SUM(f.internacoes) AS total_internacoes
FROM dbo.fato_cid10_integrado f
INNER JOIN dbo.dim_cid10 d
    ON f.chave_cid = d.chave_cid
WHERE f.ano = 2025
AND f.internacoes IS NOT NULL
GROUP BY d.capitulo
ORDER BY total_internacoes DESC;