# Ejercicio 4 - Cajero automático con reinicio en validación

try:
    saldo = int(input("Ingrese su saldo inicial: "))
    monto = int(input("Ingrese el monto a retirar: "))

    if monto < 0:
        print("Error: No se permiten valores negativos")
    elif monto > saldo:
        print("Error: Fondos insuficientes")
    else:
        saldo -= monto
        print(f"Transacción exitosa. Su saldo restante es: {saldo}")
        
        
except ValueError:
 print("Error: Debe ingresar un número válido")