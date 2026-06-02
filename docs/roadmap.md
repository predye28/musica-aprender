# 🗺️ Roadmap — musica-aprender

Plan de aprendizaje por **fases**. Regla de oro:

> **No avanzo a la siguiente fase hasta entender la actual y dejar apuntado el aprendizaje.**
> Profundidad sobre velocidad.

Cada fase tiene:
- 🎯 **Objetivo** — qué quiero lograr.
- 🧠 **Conceptos nuevos** — lo que tengo que entender (y apuntar en `docs/aprendizajes/`).
- 🛠️ **Herramienta(s) estándar** — la tecnología de la industria que toco en esta fase.
- 📝 **Entregable** — qué queda hecho y documentado.
- 🟢/🟡/⚪ **Estado** — hecho / en curso / pendiente.

---

## Fase 0 — Setup y método de trabajo  🟡

- 🎯 Montar el esqueleto del proyecto y la forma de documentar el aprendizaje.
- 🧠 Qué es un repositorio, un entorno virtual, un ADR (registro de decisión), por qué se separan `data/raw` y `data/processed`.
- 🛠️ **Git + GitHub**, **uv** (gestor de entornos/paquetes moderno), VS Code.
- 📝 Estructura de carpetas + README + roadmap + primer ADR + diario de aprendizajes.

## Fase 1 — Ingesta de datos (Data Engineering)  ⚪

- 🎯 Conseguir datos reales de música y guardarlos crudos.
- 🧠 Qué es una API, autenticación con tokens, límites de tasa (*rate limits*), formato JSON, idempotencia, por qué NO se editan los datos crudos.
- 🛠️ **Python (httpx/requests)**, y **Playwright** si hace falta scraping.
- 📝 Un script que descarga datos (ej. charts, artistas, canciones, letras) a `data/raw/`. ADR sobre **qué fuentes elegí y por qué**.
- 🔎 Fuentes candidatas a evaluar: MusicBrainz, Last.fm, Genius (letras), Spotify (con sus límites actuales), datasets públicos.

## Fase 2 — Modelado y almacenamiento  ⚪

- 🎯 Diseñar cómo se guardan los datos y cargarlos en una base de datos.
- 🧠 Tablas, claves primarias/foráneas, normalización, relaciones (artista ↔ álbum ↔ canción ↔ género), operacional vs. analítico.
- 🛠️ **PostgreSQL** (operacional) + **DuckDB** (análisis rápido con SQL sobre archivos).
- 📝 Esquema en `sql/`, script de carga, datos consultables. ADR: **Postgres vs. DuckDB y cuándo cada uno**.

## Fase 3 — Limpieza y transformación (Data Wrangling)  ⚪

- 🎯 Convertir datos crudos y sucios en datos confiables.
- 🧠 Valores faltantes, duplicados, nombres inconsistentes, tipos de datos, fechas, *data quality*.
- 🛠️ **dbt** (el estándar de transformación de datos) + SQL.
- 📝 Modelos dbt que producen tablas limpias en `data/processed/`. ADR sobre reglas de limpieza.

## Fase 4 — Orquestación / automatización  ⚪

- 🎯 Que el pipeline (ingesta → carga → limpieza) corra solo y de forma confiable.
- 🧠 Qué es un DAG, dependencias entre tareas, programación, reintentos, observabilidad.
- 🛠️ **Dagster** (o Airflow/Prefect — se decide en su ADR).
- 📝 Pipeline orquestado que se ejecuta con un comando o en horario.

## Fase 5 — Análisis exploratorio (EDA)  ⚪

- 🎯 Responder preguntas interesantes sobre la música con datos.
- 🧠 Estadística descriptiva, distribuciones, correlación ≠ causalidad, agrupaciones, sesgos.
- 🛠️ **pandas / Polars** + **Jupyter**.
- 📝 Notebook narrado respondiendo preguntas (ej.: *¿las canciones son más cortas hoy? ¿qué predice la popularidad?*).

## Fase 6 — Visualización y dashboard (BI)  ⚪

- 🎯 Comunicar hallazgos de forma visual e interactiva.
- 🧠 Qué gráfico para qué dato, principios de visualización honesta, interactividad.
- 🛠️ **Plotly** + **Streamlit** (o Metabase).
- 📝 Un dashboard navegable con las tendencias principales.

## Fase 7 — Machine Learning (modelo clásico)  ⚪

- 🎯 Construir mi primer modelo predictivo.
- 🧠 Train/test split, *features*, sobreajuste (*overfitting*), métricas, validación cruzada, *baselines*.
- 🛠️ **scikit-learn** + **MLflow** (rastreo de experimentos).
- 📝 Modelo que predice algo (ej. popularidad de una canción) con sus métricas registradas. ADR sobre elección del modelo.

## Fase 8 — NLP sobre las letras  ⚪ ⭐

- 🎯 Analizar el **texto** de las canciones (la parte más rica del proyecto).
- 🧠 Tokenización, *stopwords*, *embeddings*, modelado de temas, análisis de sentimiento, detección de idioma.
- 🛠️ **spaCy** + **Hugging Face Transformers** + **sentence-transformers**.
- 📝 Análisis de temas/sentimiento de letras + base para un **recomendador por similitud**.

## Fase 9 — Sistema de recomendación  ⚪ ⭐

- 🎯 Construir un recomendador de canciones (la joya del portafolio).
- 🧠 Filtrado colaborativo vs. basado en contenido, similitud por embeddings, evaluación de recomendadores.
- 🛠️ Lo aprendido + **FAISS**/similaridad vectorial.
- 📝 Un recomendador funcional: "si te gusta X, escucha Y".

## Fase 10 — Puesta en producción (MLOps)  ⚪

- 🎯 Servir el modelo/recomendador para que cualquiera lo use.
- 🧠 API REST, contenedores, integración continua (CI), versionado de datos/modelos, monitoreo.
- 🛠️ **FastAPI** + **Docker** + **GitHub Actions** + **DVC**.
- 📝 Una API desplegable que devuelve recomendaciones. Cierre del ciclo completo de datos.

---

## Proyecto 2 (agendado para después)

**Comparador de precios de cadenas de supermercado** (Walmart, etc.) — fuerte en
ingeniería de datos y scraping a escala, monitoreo de precios en el tiempo y detección de
anomalías. Se retomará cuando domine las bases de este proyecto.
