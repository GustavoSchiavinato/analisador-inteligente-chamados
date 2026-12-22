# 🎯 Analisador Inteligente de Chamados

### 🌎 Idiomas disponíveis

[🇧🇷 Português](README.md) |
[🇺🇸 English](README.en.md) |
[🇪🇸 Español](README.es.md)

---

## 📌 Sobre o Projeto

O **Analisador Inteligente de Chamados** é um projeto
pessoal desenvolvido para aplicar Python, SQL Server
e técnicas de Machine Learning na análise e classificação
de incidentes técnicos.

O projeto combina conhecimentos de análise de sistemas,
sustentação de aplicações, banco de dados e automação.

Seu objetivo é explorar como a Inteligência Artificial
pode auxiliar na organização e classificação de chamados
em ambientes de TI.

**Status:** Protótipo funcional em desenvolvimento.

---

## 🚀 Funcionalidades

- Consulta de chamados armazenados no SQL Server.
- Dashboard interativo desenvolvido com Streamlit.
- Indicadores operacionais de chamados.
- Gráficos por categoria e prioridade.
- Filtros por categoria, prioridade e status.
- Classificação automática de incidentes.
- Sugestão de categorias utilizando Machine Learning.
- Exibição da pontuação estimada pelo modelo.
- Identificação de classificações que precisam de revisão humana.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Aplicação |
|------------|-----------|
| Python | Desenvolvimento e automação |
| SQL Server | Armazenamento dos chamados |
| Pandas | Manipulação e análise de dados |
| Scikit-learn | Machine Learning |
| Streamlit | Dashboard interativo |
| Joblib | Persistência do modelo |
| Visual Studio Code | Ambiente de desenvolvimento |
| GitHub | Versionamento e documentação |

---

## 📊 Dashboard

O dashboard apresenta informações operacionais
sobre os chamados cadastrados no banco de dados.

### 📈 Visão Geral

- Total de chamados.
- Quantidade de chamados abertos.
- Chamados de prioridade alta.
- Distribuição por categoria.
- Distribuição por prioridade.

![Dashboard principal](imagens/dashboard.png)

### 🔎 Filtros Interativos

O sistema permite consultar chamados utilizando:

- Categoria.
- Prioridade.
- Status.

![Filtros interativos](imagens/filtros.png)

---

## 🤖 Inteligência Artificial

O sistema utiliza Machine Learning para sugerir
categorias com base na descrição de incidentes.

### Categorias disponíveis

- ERP
- Acesso
- Banco de Dados
- Integração
- Performance

### Exemplo de Classificação

**Descrição do incidente:**

"O usuário não consegue acessar o sistema após alterar a senha."

**Resultado experimental:**

- Categoria sugerida: Acesso.
- Pontuação estimada: 66,50%.

![Classificação inteligente](imagens/classificacao-ia.png)

A pontuação apresentada não representa
uma garantia de classificação correta.

A classificação deve ser validada antes
de qualquer utilização operacional.

---

## 📈 Resultados Experimentais

Durante o desenvolvimento, foram realizados
experimentos com registros sintéticos de chamados.

### Avaliação Exploratória

| Indicador | Resultado |
|-----------|-----------|
| Registros de treinamento | 180 |
| Registros de teste | 40 |
| Acurácia observada | 60% |
| Classificações corretas | 24 |
| Classificações incorretas | 16 |

### Avaliação com Exemplos Reservados

| Indicador | Resultado |
|-----------|-----------|
| Exemplos avaliados | 5 |
| Classificações corretas | 4 |
| Acurácia observada | 80% |

### Limitações

Os resultados são experimentais e foram obtidos
utilizando dados sintéticos.

A avaliação exploratória utilizou um conjunto
já analisado durante o desenvolvimento.

Os cinco exemplos reservados são insuficientes
para estimar o desempenho real do modelo.

Novas avaliações com dados inéditos e mais
representativos são necessárias.

---

## 📁 Estrutura do Projeto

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
|-- imagens/
|   |-- dashboard.png
|   |-- filtros.png
|   |-- classificacao-ia.png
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
|-- README.en.md
|-- README.es.md
```

---

## ⚙️ Ambiente de Execução

O projeto foi desenvolvido utilizando Windows,
Python e SQL Server.

### Pré-requisitos

- Python.
- SQL Server.
- Microsoft ODBC Driver 17 for SQL Server.
- Dependências Python do projeto.

### Preparação

1. Criar um ambiente virtual Python.
2. Instalar as dependências do requirements.txt.
3. Criar e configurar o banco de dados.
4. Importar os dados de demonstração.
5. Executar o treinamento do modelo.
6. Iniciar o dashboard.

### Instalação das Dependências

```powershell
python -m pip install -r requirements.txt
```

### Configuração do Banco

A conexão utiliza autenticação integrada do SQL Server.

O servidor e o banco podem ser configurados
pelas variáveis de ambiente:

```text
SQL_SERVER
SQL_DATABASE
```

### Treinamento do Modelo

Após preparar os dados:

```powershell
python src/treinar_ia.py
```

O treinamento gera o arquivo:

```text
modelos/classificador_chamados.pkl
```

O modelo treinado não está incluído no repositório.

### Executar o Dashboard

```powershell
python -m streamlit run app.py
```

O dashboard fica disponível no endereço local
informado pelo Streamlit.

---

## 🔒 Segurança e Dados

Os dados utilizados são sintéticos e destinados
à demonstração das funcionalidades.

O projeto não deve armazenar credenciais
diretamente no código-fonte.

A configuração de certificados e autenticação
deve ser adequada ao ambiente utilizado.

---

## 🔮 Melhorias Futuras

- Ampliar a base de treinamento.
- Melhorar a avaliação do classificador.
- Trabalhar com chamados mais representativos.
- Aprimorar indicadores operacionais.
- Adicionar métricas de atendimento e SLA.
- Implementar análise de tendências.
- Evoluir a interface do dashboard.
- Desenvolver relatórios gerenciais.

---

## 👨‍💻 Desenvolvedor

**Gustavo Schiavinato**

Analista de Sistemas com experiência em ERP,
SQL Server, análise de incidentes e sustentação
de aplicações.

Projeto pessoal desenvolvido para aprimorar
conhecimentos em Python, automação, análise
de dados e Inteligência Artificial.

---

## 📄 Status do Projeto

**Protótipo funcional em desenvolvimento.**

O projeto demonstra a integração entre
Python, SQL Server, Streamlit e Machine Learning.

---

### 🌎 Documentação em outros idiomas

[🇧🇷 Português](README.md) |
[🇺🇸 English](README.en.md) |
[🇪🇸 Español](README.es.md)
