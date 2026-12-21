# 🎯 Analisador Inteligente de Chamados

### Sistema de análise de incidentes com Python, SQL Server e Inteligência Artificial

Projeto desenvolvido para demonstrar conhecimentos em
análise de sistemas, sustentação de aplicações, banco de dados,
automação e Machine Learning.

---

## 📌 Sobre o projeto

O Analisador Inteligente de Chamados é uma aplicação
desenvolvida em Python para auxiliar na análise e
classificação de incidentes técnicos.

O sistema utiliza SQL Server para armazenar chamados,
Streamlit para apresentar indicadores e Scikit-learn
para realizar classificações automáticas.

O objetivo é demonstrar como técnicas de Inteligência
Artificial podem apoiar atividades de sustentação de sistemas.

---

## 🚀 Funcionalidades

- Consulta de chamados no SQL Server.
- Dashboard interativo com Streamlit.
- Indicadores de chamados.
- Gráficos por categoria e prioridade.
- Filtros por categoria, prioridade e status.
- Classificação automática de incidentes.
- Exibição da categoria sugerida pela IA.
- Exibição da pontuação estimada pelo modelo.
- Identificação de classificações que precisam de revisão manual.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|------------|-----------|
| Python | Desenvolvimento |
| SQL Server | Banco de dados |
| Pandas | Manipulação de dados |
| Scikit-learn | Machine Learning |
| Streamlit | Dashboard |
| Joblib | Persistência do modelo |
| Visual Studio Code | Ambiente de desenvolvimento |
| GitHub | Versionamento e portfólio |

---

## 🧠 Inteligência Artificial

O projeto utiliza um modelo de Machine Learning
para classificar descrições de chamados técnicos.

As categorias utilizadas são:

- ERP
- Acesso
- Banco de Dados
- Integração
- Performance

### Exemplo de classificação

Descrição:

"O usuário não consegue acessar o sistema após alterar a senha."

Resultado experimental:

Categoria sugerida: Acesso

Pontuação estimada: 66,50%

A pontuação exibida é produzida pelo modelo e não
representa uma garantia de classificação correta.

---

## 📊 Resultados experimentais

Durante o desenvolvimento, foram realizados testes
para acompanhar o comportamento do classificador.

### Avaliação exploratória

- Registros de treinamento: 180
- Registros de teste: 40
- Acurácia observada: 60%
- Classificações corretas: 24
- Classificações incorretas: 16

### Avaliação com exemplos reservados

- Chamados avaliados: 5
- Classificações corretas: 4
- Acurácia observada: 80%

Esses resultados são experimentais.

O conjunto reservado contém apenas cinco exemplos,
quantidade insuficiente para estimar o desempenho real
do modelo em produção.

Também será necessário realizar avaliações adicionais
com chamados inéditos e dados mais representativos.

---

## 📈 Dashboard

O dashboard apresenta:

- Total de chamados cadastrados.
- Quantidade de chamados abertos.
- Chamados de prioridade alta.
- Distribuição de chamados por categoria.
- Distribuição de chamados por prioridade.
- Consulta de chamados com filtros.
- Classificação de incidentes com IA.

A interface foi desenvolvida utilizando Streamlit.

---

### 📊 Visão geral do sistema

![Dashboard principal](imagens/dashboard.png)

### 🔎 Filtros interativos

![Filtros de chamados](imagens/filtros.png)

### 🤖 Classificação com Inteligência Artificial

![Classificação automática de chamados](imagens/classificacao-ia.png)

---

## 📁 Estrutura do projeto

```text
analisador-inteligente-chamados/
|
|-- .streamlit/
|   |-- config.toml
|
|-- banco/
|   |-- criar_tabelas.sql
|
|-- dados/
|   |-- chamados.csv
|   |-- chamados_novos.csv
|   |-- chamados_treinamento.csv
|
|-- src/
|   |-- analise_chamados.py
|   |-- avaliar_ia.py
|   |-- classificacao.py
|   |-- conexao_banco.py
|   |-- gerar_chamados.py
|   |-- importar_chamados.py
|   |-- processamento.py
|   |-- testar_ia.py
|   |-- treinar_ia.py
|
|-- app.py
|-- requirements.txt
|-- README.md
```

---

## ⚙️ Ambiente de execução

O projeto foi desenvolvido em ambiente Windows,
utilizando Python e SQL Server.

Para executar localmente, é necessário:

1. Ter Python instalado.
2. Criar um ambiente virtual.
3. Instalar as dependências do requirements.txt.
4. Configurar a conexão com o SQL Server.
5. Preparar o banco e os dados do projeto.
6. Gerar o modelo de classificação.

O modelo treinado não está incluído no repositório.

Depois de preparar o ambiente e gerar o modelo,
o dashboard pode ser iniciado com:

```powershell
python -m streamlit run app.py
```

---

## 🔒 Segurança e dados

Os dados utilizados para demonstração são sintéticos.

As configurações de conexão com o banco devem ser
adequadas ao ambiente local.

Senhas, tokens e outras credenciais não devem
ser publicados no repositório.

---

## 🔮 Melhorias futuras

- Ampliar a base de treinamento.
- Melhorar a avaliação do modelo.
- Implementar classificação automática em novos chamados.
- Criar indicadores adicionais de sustentação.
- Adicionar análise de tendências.
- Melhorar a experiência visual do dashboard.
- Implementar relatórios gerenciais.

---

## 👨‍💻 Desenvolvedor

**Gustavo Schiavinato**

Analista de Sistemas com experiência em ERP,
SQL Server, análise de incidentes e sustentação
de aplicações.

Projeto desenvolvido para aprimorar conhecimentos
em Python, automação, análise de dados e
Inteligência Artificial.

---

## 📄 Status

Protótipo funcional em desenvolvimento.

O sistema demonstra a integração entre
Python, SQL Server, Streamlit e Machine Learning.
