# Ejercicio 3 

def analizar_numeros(*args, **kwargs):
    
    pares = [n for n in args if  n % 2 == 0]
    impares = [n for n in args if  n % 2 != 0]

    if kwargs.get("mostrar_pares", False):
        print(f"Números pares: {pares} (Total: {len(pares)})")
    
    if kwargs.get("mostrar_impares", False):
        print(f"Números impares: {impares} (Total: {len(impares)})")



analizar_numeros(1, 2, 3, 4, 5, 6, mostrar_pares=True)
analizar_numeros(7, 8, 9, 10, mostrar_impares=True)