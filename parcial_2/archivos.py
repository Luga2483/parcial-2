import json
import os

parcial_2 = os.path.dirname(os.path.abspath(__file__))

ARCHIVO = os.path.join(parcial_2, "alumnos.json")
def cargar_datos() -> list:
    
    # Carga los alumnos desde el archivo JSON. Si no existe, devuelve una lista vacía.
    if not os.path.exists(ARCHIVO):
        return []

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        return json.load(archivo)

def guardar_datos(alumnos: list) -> None:

    # Guarda la lista de alumnos en el archivo JSON.
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(alumnos, archivo, indent=4, ensure_ascii=False)