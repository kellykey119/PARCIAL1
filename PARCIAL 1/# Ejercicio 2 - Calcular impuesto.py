# Ejercicio 2 - Calcular impuesto

while True:

    def calcular_impuesto(valor, impuesto=19):
        """
        Recibe un precio y devuelve el valor final con impuesto incluido.
        """    
        return valor + (valor * impuesto / 100)


    productos = []
    for i in range(3):
        precio = float(input(f"Ingrese el precio del producto {i+1}: "))
    productos.append(precio)

    total = 0
    for p in productos:
      total += calcular_impuesto(p)

    print(f"\nEl total con impuesto incluido es: {total}")