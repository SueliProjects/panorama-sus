USE Panorama_SUS;
GO

ALTER TABLE dbo.dim_ano
ALTER COLUMN ano SMALLINT NOT NULL;

ALTER TABLE dbo.dim_uf
ALTER COLUMN uf NVARCHAR(400) NOT NULL;

ALTER TABLE dbo.dim_cid10
ALTER COLUMN chave_cid NVARCHAR(400) NOT NULL;

ALTER TABLE dbo.dim_procedimento
ALTER COLUMN codigo_procedimento NVARCHAR(10) NOT NULL;

ALTER TABLE dbo.dim_faixa_etaria
ALTER COLUMN faixa_etaria NVARCHAR(400) NOT NULL;

GO

--Cria as chaves P
ALTER TABLE dbo.dim_ano
ADD CONSTRAINT PK_dim_ano PRIMARY KEY (ano);

ALTER TABLE dbo.dim_uf
ADD CONSTRAINT PK_dim_uf PRIMARY KEY (uf);

ALTER TABLE dbo.dim_cid10
ADD CONSTRAINT PK_dim_cid10 PRIMARY KEY (chave_cid);

ALTER TABLE dbo.dim_procedimento
ADD CONSTRAINT PK_dim_procedimento
PRIMARY KEY (codigo_procedimento);

ALTER TABLE dbo.dim_faixa_etaria
ADD CONSTRAINT PK_dim_faixa_etaria
PRIMARY KEY (faixa_etaria);

GO
-- Conferi as chaves criadas
SELECT name AS chave_primaria
FROM sys.key_constraints
WHERE type = 'PK';