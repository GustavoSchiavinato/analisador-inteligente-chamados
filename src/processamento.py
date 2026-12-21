import csv
from pathlib import Path

# Localizacao do arquivo CSV
CAMINHO = Path(__file__).resolve().parent.parent / "dados" / "chamados.csv"

def carregar_chamados():

    chamados = []

    with open(CAMINHO, mode="r", encoding="utf-8", newline="") as arquivo:

        leitor = csv.DictReader(arquivo)

        for chamado in leitor:
            chamados.append(chamado)

    return chamados


if __name__ == "__main__":

    chamados = carregar_chamados()

    print("ANALISADOR INTELIGENTE DE CHAMADOS")
    print("-----------------------------------")

    print(f"Total de chamados: {len(chamados)}")

    for chamado in chamados:

        print(
            f"Chamado: {chamado['id']} | "
            f"Categoria: {chamado['categoria']} | "
            f"Prioridade: {chamado['prioridade']}"
        )
