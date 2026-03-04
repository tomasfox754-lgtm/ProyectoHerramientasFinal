from datetime import date
from gestnjson import cargar, guardar, generar_id

ARCHIVO_LOG = "logsC.json"

def guardar_log_cantidad():
    logs = cargar(ARCHIVO_LOG)

    nuevo_log = {
        "id": generar_id(logs),
        "fecha": date.today().strftime("%Y-%m-%d"),
        "descripcion": "Se digito una cantidad no disponible",
        "accion": "solicito prestamo",
        "nombre": "nombres"

    }

    logs.append(nuevo_log)
    guardar(ARCHIVO_LOG, logs)
