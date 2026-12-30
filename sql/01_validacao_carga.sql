USE Panorama_SUS;
GO

SELECT COUNT(*) AS total_tabelas
FROM sys.tables
WHERE schema_id = SCHEMA_ID('dbo');

SELECT
    COUNT(*) AS total_registros,
    SUM(internacoes) AS total_internacoes,
    SUM(obitos) AS total_obitos,
    SUM(valor_total) AS valor_total
FROM dbo.fato_hospitalar_integrado;

SELECT
    COUNT(*) AS total_registros,
    SUM(internacoes) AS total_internacoes,
    SUM(obitos) AS total_obitos
FROM dbo.fato_cid10_integrado;