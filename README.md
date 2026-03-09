# SISTEMA GESTION DE HERRAMIENTAS COMUNITARIAS 🔧🔒️
**Version 2026 - Python - +JSON**

## PROBLEMATICA 🚩
En muchos barrios existe la costumbre de compartir herramientas entre vecinos para evitar que cada persona tenga que comprarlas todas. El problema es que, con el tiempo, se pierde el control: algunas herramientas no se devuelven a tiempo, otras se dañan y no se sabe quién las tiene, o simplemente no hay registro claro de cuántas hay disponibles.

## SOLUCION 💡

Cree un sistema de gestion de herramientas el cual registra cada vez que alguna persona del area hace las siguientes acciones:

 * Prestamos de herramientas ✅

* Dias a devolver la herramienta ✅

* Solicitud de prestamos ✅

* Prestamos pendientes ✅

Algunas funciones las tiene solamente el administrador de este sistema, el cual es el encargado de:

 * Aceptar las solicitudes de prestamos ✅
  
* Hacer observaciones ✅
  
 * Gestionar las devoluciones de las herramientas. ✅

## DETALLES PRINCIPALES 🔍️
* Despues de aplicar alguna funcion del sistema, quedara presente un registro de las cosas que se hicieron en un archivo JSON
* Validaciones para evitar digitiacion de opciones incorrectas

 ## ESTRUCTURA DEL PROYECTO 🧱

```
src/main.py/python
├── gestionherramientas.py          # Gestion de herramientas
├── gestnjson.py                    # Gestion de archivos JSON
│   ├── herramientas.json           # Datos de herramientas
│   └── logs.json                   # Datos de registro de eventos
    └── logsH.json                  # Datos de registro de eventos
    └── prestamos.json              # Datos de prestamos
    └── usuarios.json               # Datos de usuarios 
├── logs.py               # Resgistro de eventos
├── logsH.py             # MapStruct Mappers para entidades y DTOs
├── main.py              # Archivo principal que inicia el programa
├── Menu.py        # Menu principal
├── prestamos.py     # Gestion y datos de prestamos 
├── reportes.py
├── usuarios.py          # Gestion de usuarios
├── validaciones.py      # Gestion de validaciones de datos 
```

---


## PENDIENTES Y MEJORAS FUTURAS 🚧🚧
* Agregar sistema de logs de devoluciones
* Archivos JSON de devoluciones

## CONTACTO 🌐
EMAIL: Tomas.zorro28@hotmail.com

Numero TLF: + 57 3209637909
