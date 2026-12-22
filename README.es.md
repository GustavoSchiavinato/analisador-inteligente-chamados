# 🎯 Analizador Inteligente de Incidencias

### 🌎 Idiomas disponibles

[🇧🇷 Português](README.md) |
[🇺🇸 English](README.en.md) |
[🇪🇸 Español](README.es.md)

---

## 📌 Acerca del Proyecto

El **Analizador Inteligente de Incidencias** es un
proyecto personal desarrollado para aplicar Python,
SQL Server y técnicas de Machine Learning al
análisis y clasificación de incidentes técnicos.

El proyecto combina conocimientos de análisis
de sistemas, soporte de aplicaciones, bases
de datos y automatización.

Su objetivo es explorar cómo la Inteligencia
Artificial puede ayudar a organizar y clasificar
incidencias en entornos de tecnología.

**Estado:** Prototipo funcional en desarrollo.

---

## 🚀 Funcionalidades

- Consulta de incidencias almacenadas en SQL Server.
- Dashboard interactivo desarrollado con Streamlit.
- Indicadores operativos de incidencias.
- Gráficos por categoría y prioridad.
- Filtros por categoría, prioridad y estado.
- Clasificación automática de incidentes.
- Sugerencia de categorías mediante Machine Learning.
- Visualización de puntuaciones generadas por el modelo.
- Identificación de predicciones que requieren revisión humana.

---

## 🛠️ Tecnologías Utilizadas

| Tecnología | Aplicación |
|------------|------------|
| Python | Desarrollo y automatización |
| SQL Server | Almacenamiento de incidencias |
| Pandas | Procesamiento y análisis de datos |
| Scikit-learn | Machine Learning |
| Streamlit | Dashboard interactivo |
| Joblib | Persistencia del modelo |
| Visual Studio Code | Entorno de desarrollo |
| GitHub | Control de versiones y documentación |

---

## 📊 Dashboard

El dashboard presenta información operativa
sobre las incidencias almacenadas en la base de datos.

### 📈 Vista General

- Número total de incidencias.
- Cantidad de incidencias abiertas.
- Incidencias de alta prioridad.
- Distribución por categoría.
- Distribución por prioridad.

![Dashboard principal](imagens/dashboard.png)

### 🔎 Filtros Interactivos

El sistema permite consultar incidencias mediante:

- Categoría.
- Prioridad.
- Estado.

![Filtros interactivos](imagens/filtros.png)

---

## 🤖 Inteligencia Artificial

El sistema utiliza Machine Learning para sugerir
categorías a partir de las descripciones
de los incidentes.

### Categorías Disponibles

- ERP
- Acceso
- Base de Datos
- Integración
- Rendimiento

El modelo utiliza las etiquetas originales
en portugués del conjunto de entrenamiento.

### Ejemplo de Clasificación

**Descripción del incidente:**

"El usuario no puede acceder al sistema después
de cambiar su contraseña."

Esta descripción es una traducción al español
del ejemplo original utilizado en portugués.

**Resultado experimental original:**

- Categoría sugerida: Acesso (Acceso).
- Puntuación estimada: 66,50%.

![Clasificación inteligente](imagens/classificacao-ia.png)

La puntuación mostrada no garantiza
que la clasificación sea correcta.

Las predicciones deben revisarse antes
de utilizarse en procesos operativos.

---

## 📈 Resultados Experimentales

Durante el desarrollo se realizaron experimentos
utilizando registros sintéticos de incidencias.

### Evaluación Exploratoria

| Indicador | Resultado |
|-----------|-----------|
| Registros de entrenamiento | 180 |
| Registros de prueba | 40 |
| Exactitud observada | 60% |
| Clasificaciones correctas | 24 |
| Clasificaciones incorrectas | 16 |

### Evaluación con Ejemplos Reservados

| Indicador | Resultado |
|-----------|-----------|
| Ejemplos evaluados | 5 |
| Clasificaciones correctas | 4 |
| Exactitud observada | 80% |

### Limitaciones

Los resultados son experimentales y se obtuvieron
utilizando datos sintéticos.

La evaluación exploratoria utilizó un conjunto
que ya había sido analizado durante el desarrollo.

Los cinco ejemplos reservados son insuficientes
para estimar el rendimiento real del modelo.

Se necesitan nuevas evaluaciones con datos
inéditos y más representativos.

---

## 📁 Estructura del Proyecto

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

## ⚙️ Entorno de Ejecución

El proyecto fue desarrollado en Windows,
utilizando Python y SQL Server.

### Requisitos

- Python.
- SQL Server.
- Microsoft ODBC Driver 17 for SQL Server.
- Dependencias Python del proyecto.

### Preparación

1. Crear un entorno virtual de Python.
2. Instalar las dependencias de requirements.txt.
3. Crear y configurar la base de datos.
4. Importar los datos de demostración.
5. Entrenar el modelo de clasificación.
6. Iniciar el dashboard.

### Instalación de Dependencias

```powershell
python -m pip install -r requirements.txt
```

### Configuración de la Base de Datos

La conexión utiliza autenticación integrada
de SQL Server.

El servidor y la base de datos pueden configurarse
mediante las variables de entorno:

```text
SQL_SERVER
SQL_DATABASE
```

### Entrenamiento del Modelo

Después de preparar los datos:

```powershell
python src/treinar_ia.py
```

El entrenamiento genera:

```text
modelos/classificador_chamados.pkl
```

El modelo entrenado no está incluido
en el repositorio.

### Ejecutar el Dashboard

```powershell
python -m streamlit run app.py
```

El dashboard estará disponible en la dirección
local indicada por Streamlit.

---

## 🔒 Seguridad y Datos

Los datos utilizados son sintéticos y están
destinados a demostrar las funcionalidades.

Las credenciales no deben almacenarse
directamente en el código fuente.

La validación de certificados y la autenticación
deben configurarse según el entorno utilizado.

---

## 🔮 Mejoras Futuras

- Ampliar el conjunto de entrenamiento.
- Mejorar la evaluación del clasificador.
- Utilizar descripciones más representativas.
- Mejorar los indicadores operativos.
- Incorporar métricas de atención y SLA.
- Implementar análisis de tendencias.
- Mejorar la interfaz del dashboard.
- Desarrollar informes de gestión.

---

## 👨‍💻 Desarrollador

**Gustavo Schiavinato**

Analista de Sistemas con experiencia en ERP,
SQL Server, análisis de incidentes
y soporte de aplicaciones.

Proyecto personal desarrollado para mejorar
conocimientos de Python, automatización,
análisis de datos e Inteligencia Artificial.

---

## 📄 Estado del Proyecto

**Prototipo funcional en desarrollo.**

El proyecto demuestra la integración entre
Python, SQL Server, Streamlit y Machine Learning.

---

### 🌎 Otros Idiomas

[🇧🇷 Português](README.md) |
[🇺🇸 English](README.en.md) |
[🇪🇸 Español](README.es.md)
