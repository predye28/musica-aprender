# ADR-0002 — Elección de fuente de datos: MusicBrainz

- Fecha: 2026-06-02
- Estado: Aceptada
- Fase: 1

## Contexto
Para el proyecto de análisis musical necesito datos reales de canciones, artistas y géneros. La fuente debe ser gratuita, confiable y accesible sin restricciones, ya que es un proyecto de aprendizaje personal.

## Opciones que consideré
MusicBrainz	- Alta	Artistas muy nuevos o muy locales pueden faltar o estar incompletos
Last.fm	- Alta	Los géneros los pone la comunidad, pueden ser inconsistentes
Genius	- Media	Las letras las transcribe la comunidad, pueden tener errores tipográficos
Spotify - La más limpia, pero tiene restricciones de acceso nuevas
 
## Decisión
Elegimos MusicBrainz como fuente principal porque:

No requiere registro ni API key — arrancamos de inmediato.
Es una base de datos viva y verificada, usada en producción por Spotify, Apple Music y BBC.
Ofrece datos estructurados ricos: artistas, álbumes, canciones y géneros.
Sus limitaciones (artistas muy nuevos o locales incompletos) son manejables y serán nuestra primera lección real de limpieza de datos.
Complementaremos con Genius en la Fase 8 (NLP) para obtener letras de canciones.

## Consecuencias
Gano: acceso inmediato sin registro, datos verificados, fuente con respaldo de la industria.
Acepto: artistas emergentes o muy locales pueden estar incompletos — eso lo manejaremos en la Fase 3 de limpieza.

## Qué aprendí
la importancia de hacer un buen analisis sobre el datasets y donde obtenemos estos datos