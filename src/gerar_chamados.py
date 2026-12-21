import csv
import random
from pathlib import Path

# Permite reproduzir a mesma base
random.seed(42)

# Pasta do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

ARQUIVO = BASE_DIR / "dados" / "chamados_treinamento.csv"

# Exemplos de incidentes por categoria
categorias = {

    "ERP": [
        "Erro ao emitir nota fiscal",
        "Falha ao cadastrar fornecedor",
        "Problema no fechamento financeiro",
        "Erro na movimentacao de estoque",
        "Pedido nao aparece no ERP",
        "Falha ao calcular impostos",
        "Erro ao cancelar nota fiscal",
        "Problema no cadastro de produtos",
        "Falha ao gerar relatorio contabil",
        "Erro na baixa de titulos"
    ],

    "Acesso": [
        "Usuario nao consegue fazer login",
        "Senha expirada",
        "Conta de usuario bloqueada",
        "Erro de autenticacao",
        "Usuario sem permissao",
        "Falha ao redefinir senha",
        "Acesso negado ao sistema",
        "Problema com perfil de usuario",
        "Login nao reconhecido",
        "Usuario nao consegue entrar no portal"
    ],

    "Banco de Dados": [
        "Erro de conexao com SQL Server",
        "Falha ao executar consulta SQL",
        "Banco de dados indisponivel",
        "Erro em procedimento armazenado",
        "Falha na execucao de trigger",
        "Problema na integridade dos dados",
        "Erro ao realizar backup do banco",
        "Falha na restauracao do banco",
        "Consulta SQL retorna erro",
        "Erro de transacao no banco de dados"
    ],

    "Integracao": [
        "Falha na integracao com API",
        "Pedidos nao sincronizam",
        "Erro na comunicacao entre sistemas",
        "Falha na integracao de notas fiscais",
        "Dados nao chegam ao sistema externo",
        "Erro no envio de informacoes",
        "Falha no processamento de mensagens",
        "API retorna erro na requisicao",
        "Integracao de estoque interrompida",
        "Erro na transferencia de arquivos"
    ],

    "Performance": [
        "Sistema apresenta lentidao",
        "Relatorio demora para carregar",
        "Aplicacao apresenta travamentos",
        "Tela demora para responder",
        "Sistema apresenta consumo elevado de memoria",
        "Processamento muito lento",
        "Aplicacao congela durante operacao",
        "Tempo de resposta elevado",
        "Sistema fica lento em horario de pico",
        "Processo demora para finalizar"
    ]
}

# Diferentes contextos de atendimento
contextos = [
    "Usuario informou:",
    "Equipe de suporte registrou:",
    "Durante o atendimento foi relatado:",
    "Setor solicitante identificou:"
]

chamados = []

id_chamado = 2001

for categoria, descricoes in categorias.items():

    for descricao in descricoes:

        for contexto in contextos:

            chamado = {
                "id": id_chamado,
                "descricao": f"{contexto} {descricao}",
                "categoria": categoria
            }

            chamados.append(chamado)

            id_chamado += 1

# Embaralhar os registros
random.shuffle(chamados)

# Gravar arquivo CSV
with open(
    ARQUIVO,
    mode="w",
    newline="",
    encoding="utf-8"
) as arquivo:

    campos = ["id", "descricao", "categoria"]

    escritor = csv.DictWriter(
        arquivo,
        fieldnames=campos
    )

    escritor.writeheader()

    escritor.writerows(chamados)

print("=" * 50)
print("BASE DE TREINAMENTO GERADA")
print("=" * 50)

print(f"Total de chamados: {len(chamados)}")
print(f"Arquivo criado: {ARQUIVO}")

print("\nChamados por categoria:")

for categoria in categorias:
    quantidade = sum(
        1 for chamado in chamados
        if chamado["categoria"] == categoria
    )

    print(f"{categoria}: {quantidade}")
