import unicodedata


def normalizar_texto(texto):

    texto = texto.lower()

    texto = unicodedata.normalize("NFKD", texto)

    texto = "".join(
        caractere
        for caractere in texto
        if not unicodedata.combining(caractere)
    )

    return texto


def classificar_chamado(descricao):

    texto = normalizar_texto(descricao)

    categorias = {
        "Acesso": [
            "senha", "login", "permissao", "acessar",
            "acesso", "bloqueado"
        ],

        "Banco de Dados": [
            "sql", "database", "banco de dados",
            "query", "consulta sql"
        ],

        "Integracao": [
            "integracao", "integrar", "api",
            "sincronizacao"
        ],

        "Performance": [
            "lentidao", "lento", "demora",
            "travando", "performance"
        ],

        "ERP": [
            "erp", "nota fiscal", "estoque",
            "financeiro", "pedido"
        ]
    }

    pontuacoes = {}

    for categoria, palavras in categorias.items():

        pontos = sum(
            1 for palavra in palavras
            if palavra in texto
        )

        pontuacoes[categoria] = pontos

    maior_pontuacao = max(pontuacoes.values())

    if maior_pontuacao == 0:
        return "Nao identificada"

    melhores = [
        categoria
        for categoria, pontos in pontuacoes.items()
        if pontos == maior_pontuacao
    ]

    if len(melhores) > 1:
        return "Revisao manual"

    return melhores[0]


if __name__ == "__main__":

    print("=" * 50)
    print("CLASSIFICADOR DE CHAMADOS")
    print("=" * 50)

    descricao = input("\nDigite a descricao do chamado: ")

    categoria = classificar_chamado(descricao)

    print("\nRESULTADO DA CLASSIFICACAO")
    print("-" * 30)
    print(f"Descricao: {descricao}")
    print(f"Categoria sugerida: {categoria}")
