from datos.datos import asistencia

def porcentaje_asistencia():

    presentes = asistencia.count(True)

    porcentaje = (presentes / len(asistencia)) * 100

    print("\nCONTROL DE ASISTENCIA")
    print(f"Porcentaje de asistencia: {porcentaje:.2f}%")