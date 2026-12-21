from conexao_banco import conectar_banco


def analisar_chamados():

    conexao = conectar_banco()
    cursor = conexao.cursor()

    try:
        print("=" * 50)
        print("ANALISE INTELIGENTE DE CHAMADOS")
        print("=" * 50)

        # Total de chamados
        cursor.execute("SELECT COUNT(*) FROM dbo.Chamados")
        total = cursor.fetchone()[0]

        print(f"\nTotal de chamados: {total}")

        # Chamados por categoria
        print("\nCHAMADOS POR CATEGORIA")
        print("-" * 30)

        cursor.execute("""
            SELECT categoria, COUNT(*) AS quantidade
            FROM dbo.Chamados
            GROUP BY categoria
            ORDER BY quantidade DESC, categoria
        """)

        for categoria, quantidade in cursor.fetchall():
            print(f"{categoria}: {quantidade}")

        # Chamados por prioridade
        print("\nCHAMADOS POR PRIORIDADE")
        print("-" * 30)

        cursor.execute("""
            SELECT prioridade, COUNT(*) AS quantidade
            FROM dbo.Chamados
            GROUP BY prioridade
            ORDER BY quantidade DESC, prioridade
        """)

        for prioridade, quantidade in cursor.fetchall():
            print(f"{prioridade}: {quantidade}")

        # Chamados por status
        print("\nCHAMADOS POR STATUS")
        print("-" * 30)

        cursor.execute("""
            SELECT status, COUNT(*) AS quantidade
            FROM dbo.Chamados
            GROUP BY status
            ORDER BY quantidade DESC, status
        """)

        for status, quantidade in cursor.fetchall():
            print(f"{status}: {quantidade}")

    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
    analisar_chamados()
