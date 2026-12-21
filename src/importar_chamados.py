from processamento import carregar_chamados
from conexao_banco import conectar_banco


def importar_chamados():

    chamados = carregar_chamados()
    conexao = conectar_banco()
    cursor = conexao.cursor()

    inseridos = 0
    existentes = 0

    try:
        for chamado in chamados:

            id_chamado = int(chamado["id"])

            # Verificar se o chamado ja existe
            cursor.execute(
                "SELECT COUNT(*) FROM dbo.Chamados WHERE id = ?",
                id_chamado
            )

            existe = cursor.fetchone()[0]

            if existe > 0:
                existentes += 1
                continue

            # Inserir chamado no banco
            cursor.execute(
                """
                INSERT INTO dbo.Chamados
                (id, descricao, categoria, prioridade, status)
                VALUES (?, ?, ?, ?, ?)
                """,
                id_chamado,
                chamado["descricao"].strip(),
                chamado["categoria"].strip(),
                chamado["prioridade"].strip(),
                chamado["status"].strip()
            )

            inseridos += 1

        conexao.commit()

        print("IMPORTACAO CONCLUIDA COM SUCESSO!")
        print(f"Chamados importados: {inseridos}")
        print(f"Chamados que ja existiam: {existentes}")

    except Exception:
        conexao.rollback()
        print("Erro na importacao. Nenhuma alteracao foi confirmada.")
        raise

    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
    importar_chamados()
