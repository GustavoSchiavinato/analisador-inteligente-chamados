import os
import pyodbc

# Configuracoes do banco de dados
SERVIDOR = os.getenv(
    "SQL_SERVER",
    r".\SQLEXPRESS"
)

BANCO = os.getenv(
    "SQL_DATABASE",
    "DB_Chamados_IA"
)

def conectar_banco():

    conexao = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        f"SERVER={SERVIDOR};"
        f"DATABASE={BANCO};"
        "Trusted_Connection=yes;"
        "Encrypt=yes;"
        "TrustServerCertificate=no;"
    )

    return conexao


if __name__ == "__main__":

    try:
        conexao = conectar_banco()

        cursor = conexao.cursor()

        cursor.execute("SELECT COUNT(*) FROM dbo.Chamados")

        total = cursor.fetchone()[0]

        print("CONEXAO COM SQL SERVER REALIZADA COM SUCESSO!")
        print(f"Banco de dados: {BANCO}")
        print(f"Total de chamados cadastrados: {total}")

        conexao.close()

    except pyodbc.Error as erro:

        print("Erro ao conectar ao SQL Server:")
        print(erro)
