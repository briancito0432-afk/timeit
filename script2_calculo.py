def calcular_v2():
    """
    Versión basada en el segundo script (con chequeo contmed > 0).
    """
    
    # --- 1. Define las entradas aquí ---
    numeros_a_procesar = [10, 20, -5, 7, 15, -2, 8, 9, -1, 30]

    # --- 2. Inicialización de variables ---
    sumapar = 0
    sumaimp = 0
    sumapos = 0
    sumaneg = 0
    contpos = 0
    contneg = 0
    contpar = 0
    contimp = 0
    contmed = 0
    med = 0.0

    # --- 3. Bucle 'for' que procesa la lista ---
    for num in numeros_a_procesar:
        med += num
        contmed += 1

        if num < 0:
            # print("El numero es negativo") # Comentado
            sumaneg += num
            contneg += 1
        else:
            # print("El numero es positivo") # Comentado
            sumapos += num
            contpos += 1

        if num % 2 == 0:
            # print("El numero es par") # Comentado
            sumapar += num
            contpar += 1
        else:
            # print("El numero es impar") # Comentado
            sumaimp += num
            contimp += 1

    # --- 4. Cálculo de resultados (lógica del segundo script) ---
    if contmed > 0:
        med = med / contmed
    
    return (sumaneg, sumapos, sumapar, sumaimp, contneg, contpos, contpar, contimp, med)


# --- Esta parte es para probar que el script funciona ---
if __name__ == "__main__":
    
    (sumaneg, sumapos, sumapar, sumaimp, contneg, contpos, contpar, contimp, med) = calcular_v2()

    # Imprime los resultados (replicando el final del script 2)
    print("--- RESULTADOS SCRIPT 2 ---")
    
    # Esta lógica de impresión es la de tu segundo script
    if contneg > 0:
        print(f"La media de todos los numeros es {med}")
    else:
        print("No se introdujeron numeros.")
        
    print(f"La suma de los negativos es {sumaneg}")
    print(f"La suma de los positivos es {sumapos}")
    print(f"La suma de los pares es {sumapar}")
    print(f"La suma de los impares es {sumaimp}")
    print(f"La cantidad de negativos es {contneg}")
    print(f"La cantidad de positivos es {contpos}")
    print(f"La cantidad de pares es {contpar}")
    print(f"La cantidad de impares es {contimp}")
    print(f"La media de todos los numeros es {med}") # La segunda impresión de la media