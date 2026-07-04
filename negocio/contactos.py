from datos.datos import contactos

def buscar_contacto():

    nombre = input("Ingrese el nombre del contacto: ")

    if nombre in contactos:
        print("\nCONTACTO ENCONTRADO")
        print("Teléfono:", contactos[nombre]["telefono"])
        print("Correo:", contactos[nombre]["correo"])
    else:
        print("Contacto no encontrado.")