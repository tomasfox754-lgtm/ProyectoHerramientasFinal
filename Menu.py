from validaciones import validarMenu
from gestionherramientas import guardar_herramienta, actualizar_herramienta, eliminar_herramienta, listar_herramienta
from usuarios import guardar_usuario, actualizar_usuario, eliminar_usuario, listar_usuario
from prestamos import solicitar_prestamo, aprobar_rechazar_prestamo, registrar_devolucion, listar_prestamos_activos, listar_solicitudes_pendientes, mostrar_prestamos
from reportes import *



def login():

    print("BIENVENIDO AL SISTEMA")
    print("====================")
    print("1. Administrador")
    print("2. Residente")
    
    op = validarMenu("Seleccione: ", 1, 2)
    while op == None:
        op = validarMenu("Error, seleccione: ", 1, 2)
    
    if op == 1:
        clave=1234
        ingreso = int(input("Ingrese la clave de administrador: "))
        if ingreso != clave:
            ingreso=int(input("Clave incorrecta, intentelo denuevo: "))
        print("CLAVE CORRECTA, BIENVENIDO ADMINISTRADOR")
        menu_principal_admin()
    else:
        return "residente"

def menu_herramientas_admin():
    while True:
        op = validarMenu('''
    1. Agregar herramienta
    2. Actualizar herramienta
    3. Eliminar herramienta
    4. Listar herramientas
    5. Volver
    ''', 1, 5)
        while op == None:
            op = validarMenu('Error, intente nuevamente: ', 1, 5)
        
        if op == 1:
            guardar_herramienta()
        elif op == 2:
            actualizar_herramienta()
        elif op == 3:
            eliminar_herramienta()
        elif op == 4:
            listar_herramienta()
        elif op == 5:
            break

def menu_usuarios_admin():
    while True:
        op = validarMenu('''
    1. Agregar usuario
    2. Actualizar usuario
    3. Eliminar usuario
    4. Listar usuarios
    5. Salir
    ''', 1, 5)
        while op == None:
            op = validarMenu('Error intente nuevamente: ', 1, 5)
        
        if op == 1:
            guardar_usuario()
        elif op == 2:
            actualizar_usuario()
        elif op == 3:
            eliminar_usuario()
        elif op == 4:
            listar_usuario()
        elif op == 5:
            break

def menu_prestamos_admin():
    while True:
        op = validarMenu('''
    1. Ver solicitudes pendientes
    2. Aprobar/Rechazar solicitud
    3. Registrar devolución
    4. Ver préstamos activos
    5. Volver
    ''', 1, 5)
        while op == None:
            op = validarMenu('Error, intente nuevamente: ', 1, 5)
        if op == 1:
            listar_solicitudes_pendientes()
        elif op == 2:
            aprobar_rechazar_prestamo()
        elif op == 3:
            registrar_devolucion()
        elif op == 4:
            listar_prestamos_activos()
        elif op == 5:
            break

def menu_reportes_admin():
    while True:
        op = validarMenu('''
    1. Stock bajo
    2. Herramientas
    3. Volver
    ''', 1, 3)
        while op == None:
            op = validarMenu('Error: ', 1, 3)
        if op == 1:
            herramientas_stock_bajo()
        elif op == 2:
            listar_herramienta()
        elif op == 3:
            return

def menu_principal_admin():
    while True:
        op = validarMenu('''
    ===== MENÚ ADMINISTRADOR =====
    1. Gestionar Herramientas
    2. Gestionar Usuarios
    3. Gestionar Préstamos
    4. Ver reportes
    5. Salir
    ''', 1, 5)
        while op == None:
            op = validarMenu('Error, intente nuevamente: ', 1, 5)
        
        if op == 1:
            menu_herramientas_admin()
        elif op == 2:
            menu_usuarios_admin()
        elif op == 3:
            menu_prestamos_admin()
        elif op == 4:
            menu_reportes_admin()
        elif op == 5:
            print("¡Hasta luego!")
            break

def menu_residente():
    nombre = input("Ingrese su nombre: ")
    while nombre.strip() == "":
        nombre = input("Nombre no válido, ingrese nuevamente: ")
    
    while True:
        op = validarMenu(f'''
    ===== BIENVENIDO {nombre} =====
    1. Ver herramientas
    2. Solicitar préstamo
    3. Ver mis préstamos
    4. Salir
    ''', 1, 4)
        while op == None:
            op = validarMenu('Error, intente nuevamente: ', 1, 4)
        
        if op == 1:
            listar_herramienta()
        elif op == 2:
            usuario = {"id": 0, "nombres": nombre, "apellidos": "", "tipo": "residente"}
            solicitar_prestamo(usuario)
        elif op == 3:
            usuario = {"id": 0, "nombres": nombre, "apellidos": "", "tipo": "residente"}
            mostrar_prestamos(usuario)
        elif op == 4:
            print("¡Hasta luego!")
            break

def menu():
    tipo_usuario = login()
    
    if tipo_usuario == "admin":
        menu_principal_admin()
    elif tipo_usuario == "residente":
        menu_residente()