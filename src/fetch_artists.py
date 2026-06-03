import httpx
import json
import time
from pathlib import Path   #la forma moderna de manejar rutas de archivos en Python (data/raw/, etc.) sin importar si estás en Windows o Mac.

BASE_URL = "https://musicbrainz.org/ws/2"
HEADERS = {"User-Agent": "musica-aprender/0.1 (omarmr14.02@gmail.com)"} #información que le mandas a la API junto con cada petición. MusicBrainz exige un User-Agent que identifique quién hace las peticiones. Es como presentarte antes de pedir algo — si no lo mandas, te bloquea. El formato es nombre-app/version (contacto).
RAW_PATH = Path("data/raw")


# Función para buscar artistas por género
def buscar_artistas(genero: str, limite: int = 25) -> dict:
    url = f"{BASE_URL}/artist"
    params = {
        "query": f"tag:{genero}",
        "limit": limite,
        "fmt": "json"
    }
    respuesta = httpx.get(url, headers=HEADERS, params=params)
    respuesta.raise_for_status() # si la API responde con un error (ej. "acceso denegado"), esta línea lanza una excepción en vez de fallar silenciosamente. Siempre queremos saber cuando algo sale mal.
    return respuesta.json()

# función para guardar los datos crudos en un archivo JSON
def guardar_raw(datos: dict, nombre_archivo: str) -> None:
    RAW_PATH.mkdir(parents=True, exist_ok=True)
    ruta = RAW_PATH / nombre_archivo
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
    print(f"Guardado: {ruta}")

if __name__ == "__main__":
    genero = "indie"
    print(f"Buscando artistas de: {genero}")
    
    datos = buscar_artistas(genero)
    guardar_raw(datos, f"artistas_{genero}.json")
    
    time.sleep(1)
    print("Listo.")