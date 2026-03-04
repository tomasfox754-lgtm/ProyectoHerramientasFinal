from datetime import date
from gestnjson import cargar, guardar, generar_id

ARCHIVO_LOG = "logsH.json"

def guardar_log_exist():
    logs = cargar(ARCHIVO_LOG)

    nuevo_log = {
        "id": generar_id(logs),
        "fecha": date.today().strftime("%Y-%m-%d"),
        "descripcion": "Se digito una herramienta inexistente",
        "accion": "solicito prestamo",
        "nombre": "nombres"

    }

    logs.append(nuevo_log)
    guardar(ARCHIVO_LOG, logs)
