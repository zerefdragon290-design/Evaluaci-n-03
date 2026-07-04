from datos.datos import ventas

def estadisticas_ventas():
    maxima = max(ventas)
    minima = min(ventas)
    promedio = sum(ventas) / len(ventas)

    print("\nESTADÍSTICAS DE VENTAS")
    print(f"Venta máxima: {maxima}")
    print(f"Venta mínima: {minima}")
    print(f"Promedio: {promedio:.2f}")