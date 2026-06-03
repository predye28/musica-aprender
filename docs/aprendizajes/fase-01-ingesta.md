# Fase 1 — Ingesta de datos: lo que aprendí

## ¿Qué es una API?
una API es un puente entre programas, con reglas de cómo pedir las cosas. Tu código no entra a la base de datos de MusicBrainz directamente; le pide datos siguiendo sus reglas, y la API responde. 

## ¿Qué es JSON?
Es un formato de texto para guardar e intercambiar datos, hecho de diccionarios y listas anidadas.

## ¿Qué es un rate limit y por qué lo respetamos?
las APIs ponen ese límite para que nadie las sature con miles de peticiones por segundo y se caiga el servicio. No es solo de MusicBrainz, casi todas lo tienen.


## ¿Por qué guardamos los datos crudos sin tocarlos?
Guardamos los datos crudos sin tocarlos porque vienen sucios de la fuente. Mantenerlos intactos nos permite volver a empezar la limpieza cuantas veces queramos sin tener que re-descargar

## Comandos clave que usé en esta fase
- uv venv → crear un entorno virtual en python
- uv add httpx → agregar la liberia, en este caso de httpx
- uv run src/archivo.py → para ejectuar un codigo de py

## Lo que me costó / me confundió
de momento no he tenido muchos problemas y se me pudo haber si un poco confuso lo del entorno virutal