python# GENERADOR DE CONTRASEÑAS SEGURAS - PASO 2
# Este programa genera una contraseña y evalúa su fortaleza

import random
import string

# Función que genera la contraseña
def generar_contrasena(longitud):
    # Se juntan letras, números y símbolos que se pueden usar
    caracteres = string.ascii_letters + string.digits + string.punctuation
    contrasena = ""
    # Bucle: repite tantas veces como la longitud que pidió el usuario
    for i in range(longitud):
        # En cada vuelta elige un carácter al azar
        contrasena += random.choice(caracteres)
    return contrasena

# Función que evalúa que tan fuerte es la contraseña
def evaluar_fortaleza(contrasena):
    puntaje = 0
    # Condicionales: si cumple cada condición, gana puntos
    if len(contrasena) >= 8:
        puntaje += 1
    if len(contrasena) >= 12:
        puntaje += 1

    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_numero = False
    tiene_simbolo = False

    # Bucle: revisa letra por letra la contraseña
    for c in contrasena:
        if c.isupper():
            tiene_mayuscula = True
        if c.islower():
            tiene_minuscula = True
        if c.isdigit():
            tiene_numero = True
        if c in string.punctuation:
            tiene_simbolo = True

    # Se suman puntos según lo que tenga
    if tiene_mayuscula:
        puntaje += 1
    if tiene_minuscula:
        puntaje += 1
    if tiene_numero:
        puntaje += 1
    if tiene_simbolo:
        puntaje += 1

    # Según el puntaje, se dice si es débil, media o fuerte
    if puntaje <= 2:
        return "Débil 🔴"
    elif puntaje <= 4:
        return "Media 🟡"
    else:
        return "Fuerte 🟢"

# Programa principal
print("=== GENERADOR DE CONTRASEÑAS SEGURAS - PASO 2 ===")
longitud = int(input("¿De cuántos caracteres quieres tu contraseña? "))
nueva_contrasena = generar_contrasena(longitud)
print("\nTu contraseña es:", nueva_contrasena)
print("Fortaleza:", evaluar_fortaleza(nueva_contrasena))
