USE Panorama_SUS;
GO

--relacionamentos hospitalares
ALTER TABLE dbo.fato_hospitalar_integrado
ADD CONSTRAINT FK_hospitalar_ano
FOREIGN KEY (ano) REFERENCES dbo.dim_ano(ano);

ALTER TABLE dbo.fato_hospitalar_integrado
ADD CONSTRAINT FK_hospitalar_uf
FOREIGN KEY (uf) REFERENCES dbo.dim_uf(uf);

--relacionamentos CID-10

ALTER TABLE dbo.fato_cid10_integrado
ADD CONSTRAINT FK_cid10_ano
FOREIGN KEY (ano) REFERENCES dbo.dim_ano(ano);

ALTER TABLE dbo.fato_cid10_integrado
ADD CONSTRAINT FK_cid10_causa
FOREIGN KEY (chave_cid) REFERENCES dbo.dim_cid10(chave_cid);

--relacionamentos de procedimentos
ALTER TABLE dbo.procedimentos_valor_ano
ADD CONSTRAINT FK_procedimentos_ano
FOREIGN KEY (ano) REFERENCES dbo.dim_ano(ano);

ALTER TABLE dbo.procedimentos_valor_ano
ADD CONSTRAINT FK_procedimentos_codigo
FOREIGN KEY (codigo_procedimento)
REFERENCES dbo.dim_procedimento(codigo_procedimento);

--internações mensais
ALTER TABLE dbo.internacoes_mensais
ADD CONSTRAINT FK_mensais_ano
FOREIGN KEY (ano) REFERENCES dbo.dim_ano(ano);

--caráter de atendimento
ALTER TABLE dbo.carater_atendimento_ano
ADD CONSTRAINT FK_carater_ano
FOREIGN KEY (ano) REFERENCES dbo.dim_ano(ano);

--complexidade
ALTER TABLE dbo.complexidade_ano
ADD CONSTRAINT FK_complexidade_ano
FOREIGN KEY (ano) REFERENCES dbo.dim_ano(ano);

--faixa etária
ALTER TABLE dbo.internacoes_faixa_etaria_ano
ADD CONSTRAINT FK_faixa_etaria_ano
FOREIGN KEY (ano) REFERENCES dbo.dim_ano(ano);

ALTER TABLE dbo.internacoes_faixa_etaria_ano
ADD CONSTRAINT FK_faixa_etaria_categoria
FOREIGN KEY (faixa_etaria)
REFERENCES dbo.dim_faixa_etaria(faixa_etaria);

-- Sexo
ALTER TABLE dbo.internacoes_sexo_ano
ADD CONSTRAINT FK_sexo_ano
FOREIGN KEY (ano) REFERENCES dbo.dim_ano(ano);
GO
--valida relacionamentos
SELECT COUNT(*) AS total_chaves_estrangeiras
FROM sys.foreign_keys
WHERE is_disabled = 0
AND is_not_trusted = 0;