# script_edad_v1.py

# Replicando la clase inútil del original
class Edad:
    # Este método existe en el Java original pero NUNCA es llamado.
    def constante(self):
        return 100

def calcular_salario_v1():
    """
    Lógica del primer script (No optimizado), 
    con datos fijos y sin prints.
    """
    
    # --- 1. Datos fijos (reemplazan a input()) ---
    nombre = "Trabajador"
    edad = 45
    salario = 1000.0

    # --- 2. Declaración de variables (replicando el original) ---
    salar = 0.0
    calculo = 0.0
    porcentaje = 0
    constante = 0 # Esta es una VARIABLE, no el método
    multiplica = 0.0

    # --- 3. Lógica de if/else if (sin prints) ---
    if edad >= 18 and edad <= 19:
        salar = salario
        # print(...)
    elif edad >= 19 and edad <= 50:
        porcentaje = 5
        constante = 100
        multiplica = salario * porcentaje
        calculo = multiplica / constante 
        salar = salario + calculo
        # print(...)
    elif edad >= 51 and edad <= 60:
        porcentaje = 10
        constante = 100
        multiplica = salario * porcentaje
        calculo = multiplica / constante
        salar = salario + calculo
        # print(...)
    elif edad > 60:
        porcentaje = 15
        constante = 100
        multiplica = salario * porcentaje
        calculo = multiplica / constante
        salar = salario + calculo
        # print(...)
    elif edad < 18:
        # print("No tienes edad para trabajar")
        pass # No hacemos nada, solo replicamos la rama

    return salar

# --- Esto es solo para probar el script individualmente ---
if __name__ == "__main__":
    resultado = calcular_salario_v1()
    print(f"Resultado V1 (No optimizado): {resultado}")
    # Debería dar 1050.0