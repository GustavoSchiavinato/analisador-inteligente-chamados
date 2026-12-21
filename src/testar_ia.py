import joblib
from pathlib import Path

# Localizacao do modelo
BASE_DIR = Path(__file__).resolve().parent.parent

CAMINHO_MODELO = (
    BASE_DIR / "modelos" / "classificador_chamados.pkl"
)

# Carregar modelo treinado
modelo = joblib.load(CAMINHO_MODELO)

print("=" * 50)
print("ANALISADOR INTELIGENTE DE CHAMADOS")
print("CLASSIFICACAO COM MACHINE LEARNING")
print("=" * 50)

while True:

    descricao = input(
        "\nDigite a descricao do chamado (ou sair): "
    ).strip()

    if descricao.lower() == "sair":
        print("\nSistema encerrado.")
        break

    if not descricao:
        print("Digite uma descricao valida.")
        continue

    # Classificacao
    categoria = modelo.predict([descricao])[0]

    # Probabilidades estimadas
    probabilidades = modelo.predict_proba([descricao])[0]

    maior_probabilidade = max(probabilidades)

    print("\nRESULTADO DA IA")
    print("-" * 30)

    print(f"Descricao: {descricao}")
    print(f"Categoria sugerida: {categoria}")

    print(
        f"Pontuacao do modelo: "
        f"{maior_probabilidade:.2%}"
    )

    if maior_probabilidade < 0.60:
        print("Recomendacao: revisar classificacao manualmente.")

    else:
        print("Recomendacao: conferir classificacao sugerida.")
