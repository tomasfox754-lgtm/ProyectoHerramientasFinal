import os
import json

def cargar(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        return []
    try:
        with open(nombre_archivo, "r") as archivo:
            return json.load(archivo)
    except json.JSONDecodeError:
        return []
    
def guardar(nombre_archivo, datos):
    with open(nombre_archivo, "w") as archivo:
        json.dump(datos, archivo, indent=4)

def generar_id(lista):
    if not lista or not isinstance(lista, list):
        return 1
    max_id = 0
    for item in lista:
        if isinstance(item, dict) and "id" in item:
            try:
                val = int(item["id"])
            except (ValueError, TypeError):
                continue
            if val > max_id:
                max_id = val
    return max_id + 1

def generar_id_usuario(lista):
    if not lista or not isinstance(lista, list):
        return 1
    max_id = 0
    for item in lista:
        if isinstance(item, dict) and "id_usuario" in item:
            try:
                val = int(item["id_usuario"])
            except (ValueError, TypeError):
                continue
            if val > max_id:
                max_id = val
    return max_id + 1

def generar_id_prestamos(lista):
    if not lista or not isinstance(lista, list):
        return 1
    max_id = 0
    for item in lista:
        if isinstance(item, dict) and "id_prestamos" in item:
            try:
                val = int(item["id_prestamos"])
            except (ValueError, TypeError):
                continue
            if val > max_id:
                max_id = val
    return max_id + 1

def generar_id_herramientas(lista):
    if not lista or not isinstance(lista, list):
        return 1
    max_id = 0
    for item in lista:
        if isinstance(item, dict) and "id_herramienta" in item:
            try:
                val = int(item["id_herramienta"])
            except (ValueError, TypeError):
                continue
            if val > max_id:
                max_id = val
    return max_id + 1