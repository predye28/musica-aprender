# ADR-0001 — Elección del dominio (música) y del stack de aprendizaje

- **Fecha:** 2026-06-01
- **Estado:** Aceptada
- **Fase:** 0

## Contexto

Quiero un proyecto **personal de aprendizaje** que me permita recorrer **todas** las áreas
del trabajo con datos (ingeniería, modelado, limpieza, análisis, visualización, machine
learning, NLP y puesta en producción), documentando y entendiendo cada decisión. Soy
**principiante** en ciencia de datos y prefiero un avance **guiado por fases**.

Necesito decidir dos cosas: **el dominio** (sobre qué datos) y **el stack** (qué tecnología).

## Opciones que consideré

### Dominio
1. **Música** — datos numéricos (características de canciones), texto (letras → NLP),
   tiempo (charts), redes (colaboraciones). Me apasiona. Permite recomendadores y NLP,
   las dos cosas más vistosas de la ciencia de datos.
2. **Precios de supermercados** — alto impacto y útil, pero muy pesado en ingeniería/scraping
   y flojo en NLP y modelado. Mejor como segundo proyecto.
3. **Películas / fútbol / clima** — buenos, pero ninguno me mueve tanto como la música.

### Stack
- **Python + PostgreSQL/DuckDB + el "modern data stack"** (dbt, Dagster, scikit-learn,
  MLflow, spaCy/Hugging Face, FastAPI, Docker) introducido **fase por fase**.
- Alternativa: stack mínimo (solo Python + archivos). Más simple, pero aprende menos
  herramientas reales de la industria.

## Decisión

- **Dominio: música.** Es lo que más me motiva y, técnicamente, es de los dominios más
  completos para tocar todas las áreas (número + texto + tiempo + redes).
- **Stack: el estándar de la industria, introducido por fases.** Quiero aprender lo que
  realmente se usa hoy, pero sin saturarme: cada fase suma 1–2 herramientas nuevas.
- **Precios de supermercado** queda **agendado como proyecto 2**.

## Consecuencias

- ✅ Gano motivación sostenida y un portafolio que toca todo el ciclo de datos.
- ✅ Aprendo el stack que pide el mercado.
- ⚠️ El stack completo es ambicioso; lo mitigo con el avance por fases y la regla de
  "no avanzar sin entender".
- ⚠️ Riesgo conocido: Spotify restringió parte de sus *audio features* para apps nuevas.
  Se evaluará en la Fase 1 con fuentes alternativas (MusicBrainz, Last.fm, Genius, datasets
  públicos). Eso mismo será mi primera lección real de ingeniería de datos.

## Qué aprendí

- Qué es un **ADR** y por qué documentar el *porqué* de las decisiones vale más que el qué.
- Cómo elegir un dominio de datos: debe tener datos reales y gratis, que cambien en el
  tiempo, con texto y con números, y que me importen.
