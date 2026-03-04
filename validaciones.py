def validarEntero(mensaje):
    try:
        return int(input(mensaje))
    except:
        return None

def validarMenu(mensaje, minimo, maximo):
    try:
        dato = int(input(mensaje))
        if dato < minimo or dato > maximo:
            return None
        else:
            return dato
    except:
        return None

def nombre_valido(nombre):
    if nombre.strip() == "":
        print("Nombre vacío")
        return False
    return True

def validarFecha(fecha):
    # Formato esperado: YYYY-MM-DD
    if len(fecha) != 10:
        return False
    if fecha[4] != '-' or fecha[7] != '-':
        return False
    try:
        año = int(fecha[0:4])
        mes = int(fecha[5:7])
        dia = int(fecha[8:10])
        if mes < 1 or mes > 12 or dia < 1 or dia > 31:
            return False
        return True
    except:
        return False
