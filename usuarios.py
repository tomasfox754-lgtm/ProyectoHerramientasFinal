from gestnjson import cargar, guardar, generar_id_usuario
from validaciones import validarEntero, nombre_valido, validarMenu

ARCHIVO_USUARIOS = "usuarios.json"

def guardar_usuario():
    usuarios = cargar(ARCHIVO_USUARIOS)
    
    nombres = input("Nombres: ")
    while not nombre_valido(nombres) or existe_nombres(nombres, usuarios):
        nombres = input("Nombres invalidos: ")
    
    apellidos = input("Apellidos: ")
    while not nombre_valido(apellidos):
        apellidos = input("Apellidos invalidos: ")
    
    telefono = validarEntero("Teléfono: ")
    while(telefono==None):
            telefono=validarEntero("ERROR INGRESE SOLO NUMEROS ENTEROS: ")
    
    direccion = input("Dirección: ")
   
    nuevo_usuario = {
        "id_usuario": generar_id_usuario(usuarios),
        "nombres": nombres,
        "apellidos": apellidos,
        "telefono": telefono,
        "direccion": direccion,
    }
    
    usuarios.append(nuevo_usuario)
    guardar(ARCHIVO_USUARIOS, usuarios)
    print("USUARIO GUARDADO")

def listar_usuario():
    usuarios = cargar(ARCHIVO_USUARIOS)
    prestamos = cargar("prestamos.json")

    no_registrados = set()
    for p in prestamos:
        try:
            if p.get("id_usuario", None) == 0:
                nombre = p.get("nombre_usuario", "").strip()
                if nombre:
                    no_registrados.add(nombre)
        except Exception:
            continue

    if not usuarios and not no_registrados:
        print("No hay usuarios\n")
        return

    print("\n--- LISTADO DE USUARIOS ---")
    registered_fullnames = set()
    for elementos in usuarios:
        fullname = f"{elementos.get('nombres','')} {elementos.get('apellidos','')}".strip()
        registered_fullnames.add(fullname)
        print(f"ID: {elementos['id_usuario']} | {fullname}")
        print(f"   Tel: {elementos['telefono']} | Dir: {elementos['direccion']}")

    if no_registrados:
        nuevos = [n for n in no_registrados if n not in registered_fullnames]
        if nuevos:
            print("\n--- RESIDENTES NO REGISTRADOS (desde préstamos) ---")
            for nombre in nuevos:
                print(f"- {nombre}")

def actualizar_usuario():
    usuarios = cargar(ARCHIVO_USUARIOS)
    listar_usuario()
    
    id_usuario = validarEntero("ID a actualizar: ")
    while id_usuario == None:
        id_usuario = validarEntero("Error, ID: ")
    
    for elementos in usuarios:
        if id_usuario == elementos["id_usuario"]:
                while(True):
                    act_usuario = validarMenu("""
                               Ingrese el digito para actualizar:
                                1. Nombre
                                2. Apellido
                                3. Direccion
                                4. Telefono
                                5. Volver
                            """,1, 5)
                    while act_usuario==None:
                        act_usuario=validarMenu("Error, Escoja una opcion dentro de los parametros",1,5)
                    match(act_usuario):
                        case 1:
                            NuevoUsuario=input(f"Nuevo nombre de usuario: ({elementos['nombres']}): ")
                            while not nombre_valido(NuevoUsuario) or existe_nombres(NuevoUsuario, usuarios):
                                NuevoUsuario=input("INGRESE UN NOMBRE VALIDO")
                            elementos["nombres"]=NuevoUsuario
                            guardar(ARCHIVO_USUARIOS, usuarios)
                            print("usuario actualizado con exito!")
                            return
                        case 2:
                            NuevoApellido=input(f"Nuevo apellido del usuario: ({elementos['apellidos']}): ")
                            elementos["apellidos"]=NuevoApellido
                            guardar(ARCHIVO_USUARIOS, usuarios)
                            print("usuario actualizado con exito!")
                            return
                        case 3:
                            NuevoTel=validarEntero(f"Nuevo Telefono de usuario: ({elementos['telefono']}): ")
                            while(NuevoTel==None):
                                NuevoTel=validarEntero("INGRESE UN NUMERO DE TELEFONO VALIDO")
                            elementos["telefono"]=NuevoTel
                            guardar(ARCHIVO_USUARIOS, usuarios)
                            print("usuario actualizado con exito!")
                            return                        
                        case 4:
                            NuevaDireccion=input(f"Nueva direccion del usuario: ({elementos['direccion']}): ")
                            elementos["direccion"]=NuevaDireccion
                            guardar(ARCHIVO_USUARIOS, usuarios)
                            print("usuario actualizado con exito!")
                            return                        
                        case 5:
                            return
                                                               
    print("NO HAY USUARIOS PARA ACTUALIZAR")

def existe_nombres(nombres, usuarios):
    usuarios = cargar(ARCHIVO_USUARIOS)
    for elementos in usuarios:
        if nombres.lower() == elementos["nombres"].lower():
            return True
    return False


def eliminar_usuario():
    contador = 0
    usuarios = cargar(ARCHIVO_USUARIOS)
    listar_usuario()
    
    id_usuario = validarEntero("ID a eliminar: ")
    while id_usuario == None:
        id_usuario = validarEntero("Error, ID: ")
    
    for elementos in usuarios:
        if id_usuario == elementos["id_usuario"]:
            usuarios.pop(contador)
            guardar(ARCHIVO_USUARIOS, usuarios)
            print("Usuario eliminado")
            return
        contador += 1
    print("ID no encontrado")
