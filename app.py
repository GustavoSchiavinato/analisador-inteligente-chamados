import streamlit as st
import pandas as pd

import joblib
from pathlib import Path

from src.conexao_banco import conectar_banco

@st.cache_resource
def carregar_modelo():

    caminho = (
        Path(__file__).resolve().parent
        / "modelos"
        / "classificador_chamados.pkl"
    )

    return joblib.load(caminho)

# Configuracao da pagina
st.set_page_config(
    page_title="Analisador Inteligente de Chamados",
    page_icon="📊",
    layout="wide"
)


# Funcao para consultar SQL Server
def carregar_dados():

    conexao = conectar_banco()

    try:
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                SELECT id, descricao, categoria, prioridade, status
                FROM dbo.Chamados
                ORDER BY id
            """)

            colunas = [
                coluna[0]
                for coluna in cursor.description
            ]

            registros = [
                tuple(linha)
                for linha in cursor.fetchall()
            ]

            return pd.DataFrame(registros, columns=colunas)

        finally:
            cursor.close()

    finally:
        conexao.close()


# Titulo
st.title("🎯 Analisador Inteligente de Chamados")

st.caption(
    "Plataforma de análise de incidentes | "
    "Python • SQL Server • Machine Learning"
)

st.write(
    "Sistema de análise de incidentes com "
    "Python, SQL Server e Inteligência Artificial."
)

st.divider()


# Consultar banco
try:
    df = carregar_dados()

except Exception as erro:
    st.error("Não foi possível consultar o SQL Server.")
    st.exception(erro)
    st.stop()


# Indicadores
total = len(df)

abertos = (
    (df["status"] == "Aberto").sum()
)

alta_prioridade = (
    (df["prioridade"] == "Alta").sum()
)

col1, col2, col3 = st.columns(3)

col1.metric("Total de chamados", total)

col2.metric("Chamados abertos", int(abertos))

col3.metric("Prioridade alta", int(alta_prioridade))


st.divider()


# Graficos
col4, col5 = st.columns(2)

with col4:

    st.subheader("Chamados por categoria")

    if not df.empty:
        categorias = df["categoria"].value_counts()

        st.bar_chart(categorias)


with col5:

    st.subheader("Chamados por prioridade")

    if not df.empty:
        prioridades = df["prioridade"].value_counts()

        st.bar_chart(prioridades)


st.divider()


# ======================================
# FILTROS DE CHAMADOS
# ======================================

st.subheader("📋 Lista de chamados")

st.write("Utilize os filtros para consultar os incidentes.")

col_filtro1, col_filtro2, col_filtro3 = st.columns(3)

# Filtro por categoria
with col_filtro1:

    categorias = st.multiselect(
        "Categoria",
        options=sorted(df["categoria"].dropna().unique())
    )

# Filtro por prioridade
with col_filtro2:

    prioridades = st.multiselect(
        "Prioridade",
        options=sorted(df["prioridade"].dropna().unique())
    )

# Filtro por status
with col_filtro3:

    status = st.multiselect(
        "Status",
        options=sorted(df["status"].dropna().unique())
    )

# ======================================
# APLICACAO DOS FILTROS
# ======================================

df_filtrado = df.copy()

if categorias:

    df_filtrado = df_filtrado[
        df_filtrado["categoria"].isin(categorias)
    ]

if prioridades:

    df_filtrado = df_filtrado[
        df_filtrado["prioridade"].isin(prioridades)
    ]

if status:

    df_filtrado = df_filtrado[
        df_filtrado["status"].isin(status)
    ]

# Mostrar quantidade encontrada
st.write(
    f"**Chamados encontrados: {len(df_filtrado)}**"
)

# Exibir tabela filtrada
st.dataframe(
    df_filtrado,
    width="stretch",
    hide_index=True
)

st.divider()

st.header("🤖 Classificação Inteligente de Chamados")

st.write(
    "Digite a descrição de um incidente para receber "
    "uma sugestão de classificação."
)

descricao = st.text_area(
    "Descrição do chamado",
    placeholder="Exemplo: Não consigo acessar o ERP..."
)

if st.button("Classificar chamado"):

    if not descricao.strip():
        st.warning("Digite uma descrição antes de classificar.")

    else:
        try:
            modelo = carregar_modelo()

            # Remover prefixos de atendimento, quando presentes
            texto = descricao.strip()

            prefixos = (
                "Usuario informou:",
                "Equipe de suporte registrou:",
                "Durante o atendimento foi relatado:",
                "Setor solicitante identificou:"
            )

            if texto.startswith(prefixos):
                texto = texto.split(":", 1)[1].strip()

            categoria = modelo.predict([texto])[0]

            probabilidades = modelo.predict_proba([texto])[0]

            pontuacao = max(probabilidades)

            st.subheader("Resultado da IA")

            st.write(f"**Categoria sugerida:** {categoria}")

            st.write(
                f"**Pontuação estimada:** {pontuacao:.2%}"
            )

            st.warning(
                "Classificação experimental. "
                "Confirme a categoria antes de utilizá-la."
            )

            if pontuacao < 0.60:
                st.error(
                    "Pontuação abaixo do limite experimental "
                    "de 60%. Revisão manual recomendada."
                )

        except Exception as erro:
            st.error("Não foi possível executar a classificação.")
            st.exception(erro)
