import timeit

# 1. Definir el "setup": le dice a timeit qué funciones debe importar
setup_v1 = "from script1_calculo import calcular_v1"
setup_v2 = "from script2_calculo import calcular_v2"

# 2. Definir el "statement": el código que realmente se va a medir
codigo_v1 = "calcular_v1()"
codigo_v2 = "calcular_v2()"

# 3. Número de ejecuciones
# (100,000 es un buen número para un cálculo rápido)
numero_de_ejecuciones = 100000

print(f"Midiendo {numero_de_ejecuciones} ejecuciones para cada script...")

# --- Medir Script 1 ---
tiempo_v1 = timeit.timeit(stmt=codigo_v1, setup=setup_v1, number=numero_de_ejecuciones)
print("\n--- Script 1 (Original) ---")
print(f"Tiempo total: {tiempo_v1:.4f} segundos")
print(f"Tiempo promedio: {(tiempo_v1 / numero_de_ejecuciones):.8f} segundos")

# --- Medir Script 2 ---
tiempo_v2 = timeit.timeit(stmt=codigo_v2, setup=setup_v2, number=numero_de_ejecuciones)
print("\n--- Script 2 (Con 'if contmed > 0') ---")
print(f"Tiempo total: {tiempo_v2:.4f} segundos")
print(f"Tiempo promedio: {(tiempo_v2 / numero_de_ejecuciones):.8f} segundos")

# --- Comparación ---
diferencia = tiempo_v1 - tiempo_v2
print("\n--- Comparación ---")
print(f"Diferencia (V1 - V2): {diferencia:.8f} segundos")