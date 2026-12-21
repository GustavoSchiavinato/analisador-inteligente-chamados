import csv
import joblib
from pathlib import Path
from sklearn.metrics import accuracy_score

BASE_DIR = Path(__file__).resolve().parent.parent

ARQUIVO = BASE_DIR / "dados" / "chamados_novos.csv"
MODELO = BASE_DIR / "modelos" / "classificador_chamados.pkl"

# Carregar o modelo criado pelo projeto
modelo = joblib.load(MODELO)

# Ler os chamados
with open(ARQUIVO, encoding="utf-8", newline="") as arquivo:
    chamados = list(csv.DictReader(arquivo))

# Selecionar somente os cinco exemplos reservados
reservados = [
    chamado
    for chamado in chamados
    if int(chamado["id"]) in (3005, 3010, 3015, 3020, 3025)
]

descricoes = [c["descricao"] for c in reservados]
categorias_reais = [c["categoria"] for c in reservados]

# Gerar classificacoes
previsoes = modelo.predict(descricoes)

print("=" * 50)
print("AVALIACAO COM CHAMADOS RESERVADOS")
print("=" * 50)

for chamado, prevista in zip(reservados, previsoes):

    correta = chamado["categoria"]

    print(f"\nChamado: {chamado['id']}")
    print(f"Descricao: {chamado['descricao']}")
    print(f"Categoria correta: {correta}")
    print(f"Categoria prevista: {prevista}")

    if correta == prevista:
        print("Resultado: CORRETO")
    else:
        print("Resultado: INCORRETO")

acuracia = accuracy_score(categorias_reais, previsoes)

print("\n" + "=" * 50)
print(f"Total avaliado: {len(reservados)}")
print(f"Acertos: {sum(a == b for a, b in zip(categorias_reais, previsoes))}")
print(f"Acuracia neste conjunto: {acuracia:.2%}")
