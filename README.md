# 🎵 musica-aprender

Proyecto **personal de aprendizaje** de ciencia de datos, construido alrededor de un solo
dominio que me apasiona: **la música**.

La meta no es solo "tener un resultado", sino **entender y documentar cada decisión**
mientras recorro, por fases, todas las áreas del trabajo con datos:
ingeniería de datos → modelado → limpieza → análisis → visualización →
machine learning → NLP → puesta en producción (MLOps).

> Es un laboratorio de aprendizaje. Aquí está permitido equivocarse, siempre que quede
> apuntado **qué aprendí y por qué tomé cada decisión**.

---

## Cómo está organizado este repositorio

| Carpeta | Para qué sirve |
|---|---|
| `docs/roadmap.md` | El plan completo: las 10 fases del proyecto. **Empieza por aquí.** |
| `docs/decisiones/` | Diario de decisiones (ADRs): qué decidí, por qué, qué alternativas descarté. |
| `docs/aprendizajes/` | Diario de conceptos: cada cosa nueva que entiendo, explicada con mis palabras. |
| `data/raw/` | Datos crudos tal como los descargué (nunca se editan a mano). |
| `data/processed/` | Datos ya limpios y transformados, listos para analizar. |
| `notebooks/` | Cuadernos Jupyter narrados (el texto explica el *porqué*, no solo el código). |
| `src/` | Código reutilizable (scripts de ingesta, utilidades, modelos). |
| `sql/` | Consultas y definiciones de esquema de la base de datos. |

---

## Estado actual

- **Fase 0 — Setup** ✅ (en curso)
- Próxima: **Fase 1 — Ingesta de datos**

Ver el detalle y avance en [`docs/roadmap.md`](docs/roadmap.md).

---

## Cómo empezar (cuando retome el trabajo)

1. Leer el roadmap: `docs/roadmap.md`.
2. Revisar la última decisión en `docs/decisiones/`.
3. Continuar con la fase activa.

> Stack objetivo: Python · PostgreSQL/DuckDB · dbt · Dagster · pandas/Polars ·
> scikit-learn · MLflow · spaCy/Hugging Face · FastAPI · Docker.
> **Cada herramienta se introduce en su fase, no todas de golpe.**
