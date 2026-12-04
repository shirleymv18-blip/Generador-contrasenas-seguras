import random
import string

def generar_contrasena(longitud):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    contrasena = ""
    for i in range(longitud):
        contrasena += random.choice(caracteres)
    return contrasena

def evaluar_fortaleza(contrasena):
    puntaje = 0
    if len(contrasena) >= 8:
        puntaje += 1
    if len(contrasena) >= 12:
        puntaje += 1
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_numero = False
    tiene_simbolo = False
    for c in contrasena:
        if c.isupper():
            tiene_mayuscula = True
        if c.islower():
            tiene_minuscula = True
        if c.isdigit():
            tiene_numero = True
        if c in string.punctuation:
            tiene_simbolo = True
    if tiene_mayuscula:
        puntaje += 1
    if tiene_minuscula:
        puntaje += 1
    if tiene_numero:
        puntaje += 1
    if tiene_simbolo:
        puntaje += 1
    if puntaje <= 2:
        return "Débil 🔴"
    elif puntaje <= 4:
        return "Media 🟡"
    else:
        return "Fuerte 🟢"

print("=== GENERADOR DE CONTRASEÑAS SEGURAS - PASO 2 ===")
longitud = int(input("¿De cuántos caracteres quieres tu contraseña? "))
nueva_contrasena = generar_contrasena(longitud)
print("\nTu contraseña es:", nueva_contrasena)
print("Fortaleza:", evaluar_fortaleza(nueva_contrasena))
