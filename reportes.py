from gestnjson import cargar
from validaciones import validarEntero
from datetime import datetime

ARCHIVO_HERRAMIENTAS = "herramientas.json"
ARCHIVO_PRESTAMOS = "prestamos.json"

def herramientas_stock_bajo():
    herramientas = cargar(ARCHIVO_HERRAMIENTAS)
    print("\n--- STOCK BAJO (<3) ---")
    encontre = False
    for elementos in herramientas:
        if elementos["estado"] == "activa" and elementos["cantidad"] < 3:
            print(f"{elementos['nombre herramienta']} - Stock: {elementos['cantidad']}")
            encontre = True
    if not encontre:
        print("Ninguna")

