from gestnjson import cargar, guardar, generar_id_herramientas
from validaciones import *
from usuarios import *

ARCHIVO_HERRAMIENTAS = "herramientas.json"

def guardar_herramienta():
    herramientas = cargar(ARCHIVO_HERRAMIENTAS)
    
    nombre = input("Nombre de la herramienta: ")
    while not nombre_valido(nombre) or existe_nombre(nombre):
        nombre = input("Nombre inválido: ")
    
  
    categoria_op=validarMenu("""
                SELECCIONE LA CATEGORIA
                1. Jardineria
                2. Construccion
    """,1,2)
    while categoria_op == None:
        categoria_op = validarMenu("Error, seleccione una opcion dentro de los parametros: ", 1, 2)
    if categoria_op == 1:
        categoria = "jardineria"
    elif categoria_op == 2:
        categoria = "construccion"
    
    
    
    cantidad = validarEntero("Cantidad disponible: ")
    while cantidad == None or cantidad <= 0:
        cantidad = validarEntero("Cantidad inválida (debe ser mayor que 0): ")
    
    estado_op=validarMenu("""
                SELECCIONE SU ESTADO
                1. Activa
                2. En reparación
                3. Fuera de servicio
    """,1,3)
    while estado_op == None:
        estado_op = validarMenu("Error, seleccione: ", 1, 3)
    if estado_op == 1:
        estado = "activa"
    elif estado_op == 2:
        estado = "en reparación"
    else:
        estado = "fuera de servicio"
    
    valor = validarEntero("Valor estimado: $")
    while valor == None or valor < 0:
        valor = validarEntero("Valor inválido: $")
    
    nueva_herramienta = {
        "id_herramienta": generar_id_herramientas(herramientas),
        "nombre herramienta": nombre,
        "categoria": categoria,
        "cantidad": cantidad,
        "estado": estado,
        "valor": valor
    }
    
    herramientas.append(nueva_herramienta)
    guardar(ARCHIVO_HERRAMIENTAS, herramientas)
    print("¡HERRAMIENTA GUARDADA!")

def listar_herramienta():
    herramientas = cargar(ARCHIVO_HERRAMIENTAS)
    
    if not herramientas:
        print("No hay herramientas\n")
        return herramientas
    
    print("\n--- LISTADO DE HERRAMIENTAS ---")
    for h in herramientas:
        print(f"ID: {h['id_herramienta']} | {h['nombre herramienta']}")
        print(f"   Categoría: {h['categoria']}")
        print(f"   Cantidad: {h['cantidad']} | Estado: {h['estado']} | Valor: ${h['valor']}")
        print("-" * 30)

    return herramientas


def existe_nombre(nombre):
    herramientas = cargar(ARCHIVO_HERRAMIENTAS)
    for elementos in herramientas:
        if nombre.lower() == elementos["nombre herramienta"].lower():
            return True
    return False

def actualizar_herramienta():
    herramientas = cargar(ARCHIVO_HERRAMIENTAS)
    listar_herramienta()
    
    id_herramienta = validarEntero("ID a actualizar: ")
    while id_herramienta == None:
        id_herramienta = validarEntero("Error, ID: ")
    
    for elementos in herramientas:
        if id_herramienta == elementos["id_herramienta"]:
                while(True):
                    act_herramienta = validarMenu("""
                               Ingrese el digito para actualizar:
                                1. Nombre
                                2. Categoria
                                3. Estado
                                4. Stock
                                5. Valor
                                6. Volver
                            """,1, 6)
                    while act_herramienta==None:
                        act_herramienta=validarMenu("Error, Escoja una opcion dentro de los parametros",1,6)
                    match(act_herramienta):
                        case 1:
                            NuevoNombre=input(f"Nuevo nombre ({elementos['nombre herramienta']}): ")
                            while not nombre_valido(NuevoNombre) or existe_nombre(NuevoNombre):
                                NuevoNombre=input("INGRESE UN NOMBRE VALIDO")
                            elementos["nombre herramienta"]=NuevoNombre
                            guardar(ARCHIVO_HERRAMIENTAS, herramientas)
                            print("herramienta actualizada con exito")
                            return
                        case 2:
                            categoriaACT_OP = validarMenu("""
                                            SELECCIONE LA CATEGORIA
                                            1. Jardineria
                                            2. Construccion
                                """, 1, 2)
                            while categoriaACT_OP == None:
                                categoriaACT_OP = validarMenu("Error, seleccione una opcion dentro de los parametros: ", 1, 2)
                            if categoriaACT_OP == 1:
                                categoria_Actualizada = "jardineria"
                            elif categoriaACT_OP == 2:
                                categoria_Actualizada = "construccion"
                            elementos["categoria"] = categoria_Actualizada
                            guardar(ARCHIVO_HERRAMIENTAS, herramientas)
                            print("Herramienta actualizada con exito!")
                            return
                        case 3:
                            Estado_op=validarMenu("""
                                        SELECCIONE SU NUEVO ESTADO
                                        1. Activa
                                        2. En reparación
                                        3. Fuera de servicio
                            """,1,3)
                            while Estado_op == None:
                                Estado_op = validarMenu("Error, seleccione de nuevo: ", 1, 3)
                            if Estado_op == 1:
                                estado_actualizado = "activa"
                            elif Estado_op == 2:
                                estado_actualizado = "en reparación"
                            elif Estado_op == 3:
                                estado_actualizado = "fuera de servicio"
                            elementos["estado"]=estado_actualizado
                            guardar(ARCHIVO_HERRAMIENTAS, herramientas)
                            print("Herramienta actualizada con exito")
                            return
                        case 4:
                            cantidad_actualizada = validarEntero("Nueva cantidad disponible: ")
                            while cantidad_actualizada == None or cantidad_actualizada <= 0:
                                cantidad_actualizada = validarEntero("Cantidad inválida (debe ser mayor que 0): ")
                            elementos["cantidad"]=cantidad_actualizada
                            guardar(ARCHIVO_HERRAMIENTAS, herramientas)
                            print("Herramienta actualizada con exito!")
                            return
                        case 5:
                            valor_Act = validarEntero("Valor nuevo estimado: $")
                            while valor_Act == None or valor_Act < 0:
                                valor_Act = validarEntero("Valor nuevo inválido: $")
                            elementos["valor"]=valor_Act
                            guardar(ARCHIVO_HERRAMIENTAS, herramientas)
                            print("Herramienta actualizada con exito")
                            return
                        case 6:
                            return
                                                
    print("NO HAY HERRAMIENTAS PARA ACTUALIZAR")     
                            

def eliminar_herramienta():
    contador = 0
    herramientas = cargar(ARCHIVO_HERRAMIENTAS)
    listar_herramienta()
    
    id_herramienta = validarEntero("ID a eliminar: ")
    while id_herramienta == None:
        id_herramienta = validarEntero("Error, ID: ")
    
    for elementos in herramientas:
        if id_herramienta == elementos["id_herramienta"]:
            herramientas.pop(contador)
            guardar(ARCHIVO_HERRAMIENTAS, herramientas)
            print("¡Herramienta eliminada!")
            return
        contador += 1
    print("ID no encontrado")