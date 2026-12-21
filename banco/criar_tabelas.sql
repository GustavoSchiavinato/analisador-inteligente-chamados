USE DB_Chamados_IA;
GO

CREATE TABLE dbo.Chamados (
    id INT PRIMARY KEY,
    descricao NVARCHAR(500) NOT NULL,
    categoria NVARCHAR(100),
    prioridade NVARCHAR(20),
    status NVARCHAR(30)
);
GO
