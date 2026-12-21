import csv
import random
from collections import defaultdict
from pathlib import Path

import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report


BASE_DIR = Path(__file__).resolve().parent.parent
ARQUIVO = BASE_DIR / "dados" / "chamados_treinamento.csv"
MODELO = BASE_DIR / "modelos" / "classificador_chamados.pkl"

# Carregar dados
with open(ARQUIVO, encoding="utf-8", newline="") as arquivo:
    chamados = list(csv.DictReader(arquivo))

# Agrupar pelas descricoes originais de cada categoria
grupos = defaultdict(list)

for chamado in chamados:
    categoria = chamado["categoria"]
    descricao = chamado["descricao"].split(":", 1)[-1].strip()

    grupos[categoria, descricao].append(chamado)

# Separar descricoes para treino e teste
aleatorio = random.Random(42)

treino = []
teste = []

for categoria in sorted(set(c["categoria"] for c in chamados)):

    descricoes = [
        descricao
        for cat, descricao in grupos
        if cat == categoria
    ]

    aleatorio.shuffle(descricoes)

    for descricao in descricoes[:2]:
        teste.extend(grupos[categoria, descricao])

    for descricao in descricoes[2:]:
        treino.extend(grupos[categoria, descricao])

# Funcao para remover o contexto do atendimento
def limpar_descricao(texto):

    partes = texto.split(":", 1)

    if len(partes) > 1:
        return partes[1].strip()

    return texto.strip()

# Carregar novos exemplos de chamados
ARQUIVO_NOVOS = BASE_DIR / "dados" / "chamados_novos.csv"

with open(
    ARQUIVO_NOVOS,
    encoding="utf-8",
    newline=""
) as arquivo:

    novos_chamados = list(csv.DictReader(arquivo))


# Separar exemplos adicionais
novos_treinamento = []
novos_reservados = []

for chamado in novos_chamados:

    id_chamado = int(chamado["id"])

    # Reservar o ultimo exemplo de cada categoria
    if id_chamado % 5 == 0:
        novos_reservados.append(chamado)
    else:
        novos_treinamento.append(chamado)


# Adicionar somente exemplos de treinamento
treino.extend(novos_treinamento)

print(f"\nNovos exemplos de treinamento: {len(novos_treinamento)}")
print(f"Novos exemplos reservados: {len(novos_reservados)}")

# Preparar dados de treinamento
X_treino = [
    limpar_descricao(c["descricao"])
    for c in treino
]

y_treino = [
    c["categoria"]
    for c in treino
]


# Preparar dados de teste
X_teste = [
    limpar_descricao(c["descricao"])
    for c in teste
]

y_teste = [
    c["categoria"]
    for c in teste
]

# Construir modelo
modelo = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            strip_accents="unicode",
            ngram_range=(1, 2)
        )
    ),
    (
        "classificador",
        LogisticRegression(max_iter=1000)
    )
])

print("=" * 50)
print("TREINAMENTO DA IA")
print("=" * 50)

# Treinar
modelo.fit(X_treino, y_treino)

# Avaliar
previsoes = modelo.predict(X_teste)

acuracia = accuracy_score(y_teste, previsoes)

print(f"\nRegistros de treinamento: {len(treino)}")
print(f"Registros de teste: {len(teste)}")
print(f"Acuracia experimental: {acuracia:.2%}")

print("\nRelatorio de classificacao:")
print(
    classification_report(
        y_teste,
        previsoes,
        zero_division=0
    )
)

# Salvar modelo
MODELO.parent.mkdir(parents=True, exist_ok=True)
joblib.dump(modelo, MODELO)

print(f"\nModelo salvo em: {MODELO}")

print("\n" + "=" * 50)
print("ANALISE DOS ERROS DO MODELO")
print("=" * 50)

total_erros = 0

for descricao, categoria_real, categoria_prevista in zip(
    X_teste,
    y_teste,
    previsoes
):

    if categoria_real != categoria_prevista:

        total_erros += 1

        print(f"\nERRO {total_erros}")
        print(f"Descricao: {descricao}")
        print(f"Categoria correta: {categoria_real}")
        print(f"Categoria prevista: {categoria_prevista}")

print("\n" + "-" * 50)
print(f"Total de erros: {total_erros}")
print(f"Total de testes: {len(X_teste)}")
