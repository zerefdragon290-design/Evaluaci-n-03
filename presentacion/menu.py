from negocio.ventas import estadisticas_ventas
from negocio.asistencia import porcentaje_asistencia
from negocio.contactos import buscar_contacto

def menu():

    while True:

        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Estadísticas de Ventas")
        print("2. Control de Asistencia")
        print("3. Agenda de Contactos")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            estadisticas_ventas()

        elif opcion == "2":
            porcentaje_asistencia()

        elif opcion == "3":
            buscar_contacto()

        elif opcion == "4":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")