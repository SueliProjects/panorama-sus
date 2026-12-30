USE Panorama_SUS;
GO

ALTER TABLE dbo.fato_hospitalar_integrado
ALTER COLUMN uf NVARCHAR(400) NOT NULL;

ALTER TABLE dbo.fato_hospitalar_integrado
ALTER COLUMN ano SMALLINT NOT NULL;

ALTER TABLE dbo.fato_cid10_integrado
ALTER COLUMN chave_cid NVARCHAR(400) NOT NULL;

ALTER TABLE dbo.fato_cid10_integrado
ALTER COLUMN ano SMALLINT NOT NULL;

ALTER TABLE dbo.procedimentos_valor_ano
ALTER COLUMN codigo_procedimento NVARCHAR(10) NOT NULL;

ALTER TABLE dbo.procedimentos_valor_ano
ALTER COLUMN ano SMALLINT NOT NULL;

ALTER TABLE dbo.internacoes_mensais
ALTER COLUMN data DATE NOT NULL;

ALTER TABLE dbo.internacoes_mensais
ALTER COLUMN ano SMALLINT NOT NULL;

ALTER TABLE dbo.carater_atendimento_ano
ALTER COLUMN carater_atendimento NVARCHAR(400) NOT NULL;

ALTER TABLE dbo.carater_atendimento_ano
ALTER COLUMN ano SMALLINT NOT NULL;

ALTER TABLE dbo.complexidade_ano
ALTER COLUMN complexidade NVARCHAR(400) NOT NULL;

ALTER TABLE dbo.complexidade_ano
ALTER COLUMN ano SMALLINT NOT NULL;

ALTER TABLE dbo.internacoes_faixa_etaria_ano
ALTER COLUMN faixa_etaria NVARCHAR(400) NOT NULL;

ALTER TABLE dbo.internacoes_faixa_etaria_ano
ALTER COLUMN ano SMALLINT NOT NULL;

ALTER TABLE dbo.internacoes_sexo_ano
ALTER COLUMN sexo NVARCHAR(400) NOT NULL;

ALTER TABLE dbo.internacoes_sexo_ano
ALTER COLUMN ano SMALLINT NOT NULL;

GO

ALTER TABLE dbo.fato_hospitalar_integrado
ADD CONSTRAINT PK_fato_hospitalar PRIMARY KEY (uf, ano);

ALTER TABLE dbo.fato_cid10_integrado
ADD CONSTRAINT PK_fato_cid10 PRIMARY KEY (chave_cid, ano);

ALTER TABLE dbo.procedimentos_valor_ano
ADD CONSTRAINT PK_procedimentos PRIMARY KEY (codigo_procedimento, ano);

ALTER TABLE dbo.internacoes_mensais
ADD CONSTRAINT PK_internacoes_mensais PRIMARY KEY (data);

ALTER TABLE dbo.carater_atendimento_ano
ADD CONSTRAINT PK_carater_atendimento PRIMARY KEY (carater_atendimento, ano);

ALTER TABLE dbo.complexidade_ano
ADD CONSTRAINT PK_complexidade PRIMARY KEY (complexidade, ano);

ALTER TABLE dbo.internacoes_faixa_etaria_ano
ADD CONSTRAINT PK_faixa_etaria PRIMARY KEY (faixa_etaria, ano);

ALTER TABLE dbo.internacoes_sexo_ano
ADD CONSTRAINT PK_sexo PRIMARY KEY (sexo, ano);
GO
--conferi as chaves
SELECT COUNT(*) AS total_chaves_primarias
FROM sys.key_constraints
WHERE type = 'PK';