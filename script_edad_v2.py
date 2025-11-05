# script_edad_v2.py

def calcular_salario_v2():
    """
    Lógica del segundo script (Optimizado), 
    con datos fijos y sin prints.
    """
    
    # --- 1. Datos fijos (reemplazan a input()) ---
    nombre = "Trabajador"
    edad = 45
    salario = 1000.0

    # --- 2. Variables (solo las necesarias) ---
    porcentaje = 0.0

    # --- 3. Lógica de cálculo de porcentaje ---
    if edad < 18:
        # print("No tienes edad para trabajar")
        return 0.0 # Replicando la salida del programa
    elif edad >= 18 and edad <= 19:
        porcentaje = 0.0
    elif edad >= 20 and edad <= 50: # Lógica corregida
        porcentaje = 5.0
    elif edad >= 51 and edad <= 60:
        porcentaje = 10.0
    else: # edad > 60
        porcentaje = 15.0

    # --- 4. Cálculo e impresión final ---
    salarFinal = salario * (1.0 + (porcentaje / 100.0))
    
    return salarFinal

# --- Esto es solo para probar el script individualmente ---
if __name__ == "__main__":
    resultado = calcular_salario_v2()
    print(f"Resultado V2 (Optimizado): {resultado}")
    # Debería dar 1050.0