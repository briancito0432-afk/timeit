# medir_edad.py
import timeit

# 1. Definir el "setup": le dice a timeit qué funciones debe importar
setup_v1 = "from script_edad_v1 import calcular_salario_v1"
setup_v2 = "from script_edad_v2 import calcular_salario_v2"

# 2. Definir el "statement": el código que realmente se va a medir
codigo_v1 = "calcular_salario_v1()"
codigo_v2 = "calcular_salario_v2()"

# 3. Número de ejecuciones
# (1 millón es un buen número para cálculos tan rápidos)
numero_de_ejecuciones = 1_000_000

print(f"Midiendo {numero_de_ejecuciones} ejecuciones para cada script...")

# --- Medir Script 1 (No optimizado) ---
tiempo_v1 = timeit.timeit(stmt=codigo_v1, setup=setup_v1, number=numero_de_ejecuciones)
print("\n--- Script 1 (No Optimizado) ---")
print(f"Tiempo total: {tiempo_v1:.4f} segundos")
print(f"Tiempo promedio: {(tiempo_v1 / numero_de_ejecuciones):.9f} segundos")

# --- Medir Script 2 (Optimizado) ---
tiempo_v2 = timeit.timeit(stmt=codigo_v2, setup=setup_v2, number=numero_de_ejecuciones)
print("\n--- Script 2 (Optimizado) ---")
print(f"Tiempo total: {tiempo_v2:.4f} segundos")
print(f"Tiempo promedio: {(tiempo_v2 / numero_de_ejecuciones):.9f} segundos")

# --- Comparación ---
diferencia = tiempo_v1 - tiempo_v2
diferencia_porc = ((tiempo_v1 - tiempo_v2) / tiempo_v1) * 100

print("\n--- Comparación ---")
print(f"Diferencia (V1 - V2): {diferencia:.8f} segundos")
if diferencia > 0:
    print(f"El Script 2 (optimizado) fue un {diferencia_porc:.2f}% más rápido.")
else:
    print(f"El Script 1 (no optimizado) fue un {abs(diferencia_porc):.2f}% más rápido.")