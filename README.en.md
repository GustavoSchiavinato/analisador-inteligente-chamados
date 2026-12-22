# 🎯 Intelligent IT Ticket Analyzer

### 🌎 Available Languages

[🇧🇷 Português](README.md) |
[🇺🇸 English](README.en.md) |
[🇪🇸 Español](README.es.md)

---

## 📌 About the Project

The **Intelligent IT Ticket Analyzer** is a personal
project developed to apply Python, SQL Server,
and Machine Learning techniques to technical
incident analysis and classification.

The project combines knowledge of systems analysis,
application support, databases, and automation.

Its purpose is to explore how Artificial Intelligence
can assist with organizing and classifying
IT support tickets.

**Status:** Functional prototype under development.

---

## 🚀 Features

- Retrieve tickets stored in SQL Server.
- Interactive dashboard built with Streamlit.
- Operational ticket indicators.
- Charts by category and priority.
- Filters by category, priority, and status.
- Automated incident classification.
- Category suggestions using Machine Learning.
- Display of model-generated confidence scores.
- Identification of predictions requiring human review.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Development and automation |
| SQL Server | Ticket storage |
| Pandas | Data processing and analysis |
| Scikit-learn | Machine Learning |
| Streamlit | Interactive dashboard |
| Joblib | Model persistence |
| Visual Studio Code | Development environment |
| GitHub | Version control and documentation |

---

## 📊 Dashboard

The dashboard displays operational information
about tickets stored in the database.

### 📈 Overview

- Total number of tickets.
- Number of open tickets.
- High-priority tickets.
- Ticket distribution by category.
- Ticket distribution by priority.

![Main Dashboard](imagens/dashboard.png)

### 🔎 Interactive Filters

The system allows users to filter tickets by:

- Category.
- Priority.
- Status.

![Interactive Filters](imagens/filtros.png)

---

## 🤖 Artificial Intelligence

The system uses Machine Learning to suggest
ticket categories based on incident descriptions.

### Available Categories

- ERP
- Access
- Database
- Integration
- Performance

The model uses the original Portuguese category
labels from the training dataset.

### Classification Example

**Incident description:**

"The user cannot access the system after changing the password."

This is an English translation of the original
Portuguese test description.

**Original experimental result:**

- Suggested category: Acesso (Access).
- Estimated model score: 66.50%.

![AI Classification](imagens/classificacao-ia.png)

The displayed score does not guarantee
classification accuracy.

Predictions should be reviewed before
being used in operational processes.

---

## 📈 Experimental Results

During development, several experiments
were conducted using synthetic IT tickets.

### Exploratory Evaluation

| Metric | Result |
|--------|--------|
| Training records | 180 |
| Test records | 40 |
| Observed accuracy | 60% |
| Correct classifications | 24 |
| Incorrect classifications | 16 |

### Reserved Examples Evaluation

| Metric | Result |
|--------|--------|
| Evaluated examples | 5 |
| Correct classifications | 4 |
| Observed accuracy | 80% |

### Limitations

These results are experimental and were obtained
using synthetic data.

The exploratory evaluation used a test set
that had already been examined during development.

The five reserved examples are insufficient
to estimate real-world model performance.

Further evaluation using unseen and more
representative data is necessary.

---

## 📁 Project Structure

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

## ⚙️ Development Environment

The project was developed using Windows,
Python, and SQL Server.

### Requirements

- Python.
- SQL Server.
- Microsoft ODBC Driver 17 for SQL Server.
- Project Python dependencies.

### Setup

1. Create a Python virtual environment.
2. Install dependencies from requirements.txt.
3. Create and configure the database.
4. Import sample data.
5. Train the classification model.
6. Launch the dashboard.

### Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Database Configuration

The connection uses SQL Server integrated authentication.

The server and database can be configured through
the following environment variables:

```text
SQL_SERVER
SQL_DATABASE
```

### Model Training

After preparing the data:

```powershell
python src/treinar_ia.py
```

The training process generates:

```text
modelos/classificador_chamados.pkl
```

The trained model is not included in the repository.

### Run the Dashboard

```powershell
python -m streamlit run app.py
```

The dashboard will be available at the local
address provided by Streamlit.

---

## 🔒 Security and Data

The project uses synthetic data for demonstration.

Credentials should not be stored directly
in the source code.

Certificate validation and authentication settings
should be appropriate for the target environment.

---

## 🔮 Future Improvements

- Expand the training dataset.
- Improve model evaluation.
- Use more representative ticket descriptions.
- Enhance operational indicators.
- Add service-level agreement (SLA) metrics.
- Implement trend analysis.
- Improve the dashboard interface.
- Develop management reports.

---

## 👨‍💻 Developer

**Gustavo Schiavinato**

Systems Analyst experienced in ERP systems,
SQL Server, incident analysis, and application support.

This personal project was developed to strengthen
skills in Python, automation, data analysis,
and Artificial Intelligence.

---

## 📄 Project Status

**Functional prototype under development.**

The project demonstrates the integration of
Python, SQL Server, Streamlit, and Machine Learning.

---

### 🌎 Other Languages

[🇧🇷 Português](README.md) |
[🇺🇸 English](README.en.md) |
[🇪🇸 Español](README.es.md)
