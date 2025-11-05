def calcular_v1():
    """
    Versión basada en el primer script (Rematepreg).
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
    num_ = 0  # No usada
    contmed = 0
    med = 0.0
    media = 1.0 # No usada
    
    # --- 3. Bucle 'for' que procesa la lista (reemplaza el 'while') ---
    for num in numeros_a_procesar:
        
        med += num
        med = med + num # Replicando la lógica original de Java
        contmed += 1

        if num < 0:
            # print("El numero es negativo") # Comentado para timeit
            sumaneg += num
            contneg += 1
        else:
            # print("El numero es positivo") # Comentado
            sumapos += num
            contpos += 1

        if num % 2 == 0:
            # print("El numero es e par") # Comentado
            sumapar += num
            contpar += 1
        else:
            # print("El numero es impar") # Comentado
            sumaimp += num
            contimp += 1

    # --- 4. Cálculo de resultados (lógica del primer script) ---
    # Se pone float para que coja la parte entera y la decimal.
    med = med / contmed
    
    # Devolvemos los resultados para que el programa "haga algo"
    return (sumaneg, sumapos, sumapar, sumaimp, contneg, contpos, contpar, contimp, med)


# --- Esta parte es para probar que el script funciona ---
# (timeit no ejecutará esto, solo importará la función)
if __name__ == "__main__":
    
    # Llama a la función de cálculo
    (sumaneg, sumapos, sumapar, sumaimp, contneg, contpos, contpar, contimp, med) = calcular_v1()

    # Imprime los resultados (replicando el final del script 1)
    print("--- RESULTADOS SCRIPT 1 ---")
    print(f"La suma de los negativos es {sumaneg}")
    print(f"La suma de los positivos es {sumapos}")
    print(f"La suma de los pares es {sumapar}")
    print(f"La suma de los impares es {sumaimp}")
    print(f"La cantidad de negativos es {contneg}")
    print(f"La cantidad de positivos es {contpos}")
    print(f"La cantidad de pares es {contpar}")
    print(f"La cantidad de impares es {contimp}")
    print(f"La media de todos los numeros es {med}")