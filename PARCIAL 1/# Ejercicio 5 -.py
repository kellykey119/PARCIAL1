# Ejercicio 5 - Gestión de productos con reinicio

def total_productos(lista):
    return len(lista)

def precio_promedio(lista):
    return sum(p['precio'] for p in lista) / len(lista) if lista else 0

def producto_mas_caro(lista):
    return max(lista, key=lambda x: x['precio']) if lista else None

def producto_mas_barato(lista):
    return min(lista, key=lambda x: x['precio']) if lista else None

while True:
    productos = []

    print("\n=== Gestión de productos ===")
    print("Escriba 'fin' cuando desee terminar la carga.\n")

    while True:
        nombre = input("Ingrese el nombre del producto (o 'fin' para salir): ")
        if nombre.lower() == "fin":
            break
        try:
            precio = float(input("Ingrese el precio del producto: "))
            productos.append({"nombre": nombre, "precio": precio})
        except ValueError:
            print(" Error: ingrese un número válido para el precio.")

    if not productos:
        print(" No se ingresaron productos.")
    else:
        print("\n=== Reporte final ===")
        print(f"Total de productos: {total_productos(productos)}")
        print(f"Precio promedio: {precio_promedio(productos):.2f}")

        caro = producto_mas_caro(productos)
        barato = producto_mas_barato(productos)
        print(f"Producto más caro: {caro['nombre']} (${caro['precio']})")
        print(f"Producto más barato: {barato['nombre']} (${barato['precio']})")

        
        print("\nProductos ordenados de mayor a menor precio:")
        ordenados = sorted(productos, key=lambda x: x['precio'], reverse=True)
        for p in ordenados:
            print(f"- {p['nombre']}: ${p['precio']}")

    
    opcion = input("\n¿Desea iniciar de nuevo? (s/n): ")
    if opcion.lower() != "s":
        print("Programa finalizado.")
        break