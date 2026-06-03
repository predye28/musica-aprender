## Cosas importantes para entender:

# porque tenemos un pyproject.toml

Es el documento de identidad de tu proyecto Python. Le dice a cualquier herramienta (y persona) tres cosas:

Cómo se llama el proyecto y qué Python necesita.
Qué librerías debe instalar para que funcione.
Cómo configurar las herramientas del proyecto (uv, etc.).
Por qué existe: sin él, cada quien instala versiones distintas y el proyecto deja de funcionar en otras máquinas ("en la mía sí funciona"). Con él, un solo comando (uv sync) reproduce el entorno idéntico en cualquier lado.

# ¿Por qué esta estructura de carpetas?

data/raw/	Datos originales intactos. Nunca se editan. Si algo sale mal, siempre puedes volver a empezar desde aquí.
data/processed/	Datos ya limpios, listos para analizar. Se generan desde raw, nunca al revés.
docs/decisiones/	El porqué de cada decisión importante (ADRs).
docs/libro/	tener todo mi aprendizaje guardado a mi manera
docs/recetario/	Comandos y pasos para repetir tareas concretas.
notebooks/	Análisis exploratorio narrado (Jupyter).
src/	Código reutilizable (scripts, funciones, modelos).
sql/	Esquemas y consultas de base de datos.

# Crear un entorno virtual

cd C:\Users\omarm\Documents\musica-aprender
uv venv

Activate with: .venv\Scripts\activate

## si queremos ejectuar un script:
uv run src/fetch_artists.py

# crear repo desde la terminal y eso por esa parte

verificar que tenemos instalado el GitHub CLI con el
gh --version

si no lo instalamos con: winget install --id GitHub.cli

para craer el repo seria primero logearnos con github: gh auth login

ahora lo creamos de esta manera:

gh repo create musica-aprender --public --source=. --remote=origin --push



# LIBRERIAS INSTALADAS

## httpx

Cuando tu código Python quiere pedirle datos a internet (a una API), necesita una herramienta que sepa hacer eso. httpx es esa herramienta.

Piénsalo así: tú abres el navegador y escribes una URL para ver una página. httpx hace lo mismo, pero desde tu código Python, y en vez de mostrarte una página visual, te devuelve los datos crudos (en formato JSON) para que los proceses.

Con uv instalar una librería es así:

uv add httpx


# Datasets

## MusicBrainz
Elegimos MusicBrainz como fuente principal porque:

No requiere registro ni API key — arrancamos de inmediato.
Es una base de datos viva y verificada, usada en producción por Spotify, Apple Music y BBC.
Ofrece datos estructurados ricos: artistas, álbumes, canciones y géneros.
Sus limitaciones (artistas muy nuevos o locales incompletos) son manejables y serán nuestra primera lección real de limpieza de datos.