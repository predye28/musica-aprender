import json
from pathlib import Path

RAW_PATH = Path("data/raw")

def cargar_json(nombre_archivo: str) -> dict:
    ruta = RAW_PATH / nombre_archivo
    with open(ruta, "r", encoding="utf-8") as f:
        datos = json.load(f)
    return datos


def mostrar_nombres(datos: dict) -> None:
    artistas = datos["artists"]
    print(f"Total de artistas en la respuesta: {len(artistas)}\n")
    
    for i, artista in enumerate(artistas, start=1):
        nombre = artista["name"]
        pais = artista.get("country", "—")
        score = artista["score"]
        print(f"{i:2}. {nombre} (país: {pais}, score: {score})")

if __name__ == "__main__":
    datos = cargar_json("artistas_rock.json")
    mostrar_nombres(datos)