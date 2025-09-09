# Ejercicio 1 

while True:
    numero = int(input("\nIngrese un número entero positivo (0 para salir): "))

    if numero == 0:  
        print("Saliendo del programa...")
        break

    if numero < 0:
        print("Debe ingresar un número mayor a cero.")
    else:
        tabla_mas_larga = 0
        numero_tabla_mas_larga = 0

        
        for i in range(1, numero + 1):
            print(f"\nTabla del {i}")
            contador = 0
            for j in range(1, numero + 1):
                print(f"{i} x {j} = {i*j}")
                contador += 1

            
            if contador > tabla_mas_larga:
                tabla_mas_larga = contador
                numero_tabla_mas_larga = i

        print(f"\nLa tabla más larga es la {numero_tabla_mas_larga} con {tabla_mas_larga} operaciones.")