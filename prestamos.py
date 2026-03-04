from gestnjson import cargar, guardar, generar_id
from validaciones import validarEntero, validarMenu
from datetime import datetime, timedelta
from gestionherramientas import *
from logs import guardar_log_fecha
from logsH import guardar_log_exist
from logsC import guardar_log_cantidad
ARCHIVO_PRESTAMOS = "prestamos.json"
ARCHIVO_HERRAMIENTAS = "herramientas.json"
ARCHIVO_USUARIOS = "usuarios.json"

def solicitar_prestamo(usuario):
    prestamos = cargar(ARCHIVO_PRESTAMOS)
    guardar_log_exist()
    listar_herramienta()
    herramientas = cargar(ARCHIVO_HERRAMIENTAS)
    id_herramienta = validarEntero("ID de la herramienta: ")
    while id_herramienta == None:
        id_herramienta = validarEntero("Error, ID: ")
        guardar_log_exist
    
    herramienta = None
    for elementos in herramientas:
        if elementos.get("id_herramienta") == id_herramienta and elementos.get("estado") == "activa" and elementos.get("cantidad", 0) > 0:
            herramienta = elementos
            break
    
    if not herramienta:
        print("Herramienta no disponible")
        return
    
    cantidad = validarEntero(f"Cantidad (máx {herramienta['cantidad']}): ")
    while cantidad == None or cantidad <= 0 or cantidad > herramienta["cantidad"]:
        cantidad=validarEntero ("error cantidad no valida")
        guardar_log_cantidad
        cantidad = validarEntero(f"Cantidad válida (1-{herramienta['cantidad']}): ")
        
    
    dias = validarEntero("Días de préstamo: ")
    guardar_log_fecha()
    while dias == None or dias <= 0:
        dias = validarEntero("Cantidad de días inválido, ingrese una cantidad valida: ")
        guardar_log_fecha
    
    fecha_estimada = (datetime.now() + timedelta(days=dias)).strftime("%Y-%m-%d")
    motivo = input("Motivo (opcional): ")
    
    id_usuario = usuario.get("id_usuario", usuario.get("id", 0))
    if id_usuario == 0:
        nombre_usuario = f"{usuario.get('nombres','')} {usuario.get('apellidos','')} (Residente)"
    else:
        nombre_usuario = f"{usuario.get('nombres','')} {usuario.get('apellidos','')}"
    
    nueva_solicitud = {
        "id_prestamos": generar_id(prestamos),
        "id_usuario": id_usuario,
        "nombre_usuario": nombre_usuario,
        "id_herramienta": id_herramienta,
        "nombre_herramienta": herramienta.get("nombre herramienta", herramienta.get("nombre", "")),
        "cantidad_solicitada": cantidad,
        "fecha_solicitud": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "fecha_estimada": fecha_estimada,
        "estado": "pendiente",
        "motivo": motivo,
        "observaciones": ""
    }
    
    prestamos.append(nueva_solicitud)
    guardar(ARCHIVO_PRESTAMOS, prestamos)
    
    print("¡SOLICITUD ENVIADA!")

def listar_solicitudes_pendientes():
    prestamos = cargar(ARCHIVO_PRESTAMOS)
    pendientes = [elementos for elementos in prestamos if elementos.get("estado") == "pendiente"]
    
    if not pendientes:
        print("No hay solicitudes pendientes")
        return
    
    print("\n--- SOLICITUDES PENDIENTES ---")
    for p in pendientes:
        print(f"ID: {p.get('id_prestamos')} | {p.get('nombre_usuario')}")
        print(f"   Herramienta: {p.get('nombre_herramienta')} x{p.get('cantidad_solicitada')}")
        print(f"   Fecha: {p.get('fecha_solicitud')}")

def aprobar_rechazar_prestamo():
    prestamos = cargar(ARCHIVO_PRESTAMOS)
    listar_solicitudes_pendientes()
    
    id_solicitud = validarEntero("ID de solicitud: ")
    while id_solicitud == None:
        id_solicitud = validarEntero("Error, ID: ")
    
    solicitud = None
    for elementos in prestamos:
        if elementos["id_prestamos"] == id_solicitud and elementos["estado"] == "pendiente":
            solicitud = elementos
            break
    
    if not solicitud:
        print("Solicitud no encontrada")
        return
    
    herramientas = listar_herramienta()
    herramienta = None
    for elementos in herramientas:
        if elementos.get("id_herramienta") == solicitud.get("id_herramienta"):
            herramienta = elementos
            break

    if not herramienta:
        print("Herramienta asociada a la solicitud no encontrada")
        return
    
    print(f"Disponible: {herramienta.get('cantidad',0)} | Solicitado: {solicitud.get('cantidad_solicitada')}")
    print("1. Aprobar")
    print("2. Rechazar")
    op = validarMenu("Seleccione: ", 1, 2)
    while op == None:
        op = validarMenu("Error: ", 1, 2)
    
    if op == 1:
        if herramienta.get("cantidad",0) >= solicitud.get("cantidad_solicitada",0):
            herramienta["cantidad"] = herramienta.get("cantidad",0) - solicitud.get("cantidad_solicitada",0)
            solicitud["estado"] = "activo"
            solicitud["fecha_inicio"] = datetime.now().strftime("%Y-%m-%d")
            observaciones = input("Observaciones: ")
            solicitud["observaciones"] = observaciones
            guardar(ARCHIVO_HERRAMIENTAS, herramientas)
            print("¡Préstamo aprobado!")
        else:
            print("Stock insuficiente")
            op = 2
    
    if op == 2:
        solicitud["estado"] = "rechazado"
        motivo = input("Motivo del rechazo: ")
        solicitud["observaciones"] = f"RECHAZADO: {motivo}"
        print("Solicitud rechazada")
    
    guardar(ARCHIVO_PRESTAMOS, prestamos)
    

def registrar_devolucion():
    prestamos = cargar(ARCHIVO_PRESTAMOS)
    activos = [elementos for elementos in prestamos if elementos["estado"] == "activo"]
    
    if not activos:
        print("No hay préstamos activos")
        return
    
    print("\n--- PRÉSTAMOS ACTIVOS ---")
    for elemento in activos:
        print(f"ID: {elemento['id_prestamos']} | {elemento['nombre_herramienta']} a {elemento['nombre_usuario']}")
    
    id_prestamo = validarEntero("ID del préstamo: ")
    while id_prestamo == None:
        id_prestamo = validarEntero("Error, ID: ")
    
    prestamo = None
    for elementos in prestamos:
        if elementos["id_prestamos"] == id_prestamo and elementos["estado"] == "activo":
            prestamo = elementos
            break
    
    if not prestamo:
        print("Préstamo no encontrado")
        return
    
    herramientas = listar_herramienta()
    for elementos in herramientas:
        if elementos["id_herramienta"] == prestamo["id_herramienta"]:
            elementos["cantidad"] += prestamo["cantidad_solicitada"]
            break
    
    prestamo["estado"] = "devuelto"
    prestamo["fecha_devolucion"] = datetime.now().strftime("%Y-%m-%d")
    
    guardar(ARCHIVO_HERRAMIENTAS, herramientas)
    guardar(ARCHIVO_PRESTAMOS, prestamos)
    
    
    print("¡Devolución registrada!")

def listar_prestamos_activos():
    prestamos = cargar(ARCHIVO_PRESTAMOS)
    activos = [elementos for elementos in prestamos if elementos["estado"] == "activo"]
    hoy = datetime.now().date()
    
    if not activos:
        print("No hay préstamos activos")
        return
    
    print("\n--- PRÉSTAMOS ACTIVOS ---")
    for elementos in activos:
        fecha_est = datetime.strptime(elementos["fecha_estimada"], "%Y-%m-%d").date()
        dias = (fecha_est - hoy).days
        estado = "VENCIDO" if dias < 0 else f"{dias} días restantes"
        print(f"ID: {elementos['id_prestamos']} | {elementos['nombre_herramienta']} - {elementos['nombre_usuario']}")
        print(f"   Devuelve: {elementos['fecha_estimada']} | {estado}")

def mostrar_prestamos(usuario):
    prestamos = cargar(ARCHIVO_PRESTAMOS)
    id_usuario = usuario.get("id_usuario", usuario.get("id", 0))
    if id_usuario == 0:
        nombre = usuario.get("nombres", "")
        mis_prestamos = [p for p in prestamos if nombre and nombre in p.get("nombre_usuario", "")]
    else:
        mis_prestamos = [p for p in prestamos if p.get("id_usuario") == id_usuario]

    if not mis_prestamos:
        print("No tienes préstamos")
        return

    print("\n--- MIS PRÉSTAMOS ---")
    for elementos in mis_prestamos:
        print(f"ID: {elementos.get('id_prestamos')} | Estado: {elementos.get('estado')}")
        print(f"   Herramienta: {elementos.get('nombre_herramienta')} x{elementos.get('cantidad_solicitada')}")
        print(f"   Fecha solicitud: {elementos.get('fecha_solicitud')}")