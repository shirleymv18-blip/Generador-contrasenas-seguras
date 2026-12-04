import random
import string
historial = []
def generar_contrasena(longitud, usar_mayus, usar_numeros, usar_simbolos):
    caracteres = string.ascii_lowercase
    if usar_mayus:
        caracteres += string.ascii_uppercase
    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += "!@#$%&*"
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
    tiene_mayus = False
    tiene_num = False
    tiene_simbolo = False
    for c in contrasena:
        if c.isupper():
            tiene_mayus = True
        if c.isdigit():
            tiene_num = True
        if c in "!@#$%&*":
            tiene_simbolo = True
    if tiene_mayus:
        puntaje += 1
    if tiene_num:
        puntaje += 1
    if tiene_simbolo:
        puntaje += 1
    if puntaje <= 2:
        return "DEBIL"
    elif puntaje <= 4:
        return "MEDIA"
    else:
        return "FUERTE"
print("=== GENERADOR DE CONTRASENAS SEGURAS ===")
while True:
    try:
        longitud = int(input("Cuantos caracteres quieres? (4-20): "))
        if 4 <= longitud <= 20:
            break
        else:
            print("Por favor, entre 4 y 20")
    except:
        print("Escribe solo numeros")
usar_mayus = input("Quieres mayusculas? (s/n): ").lower() == "s"
usar_numeros = input("Quieres numeros? (s/n): ").lower() == "s"
usar_simbolos = input("Quieres simbolos? (s/n): ").lower() == "s"
nueva = generar_contrasena(longitud, usar_mayus, usar_numeros, usar_simbolos)
fortaleza = evaluar_fortaleza(nueva)
print(f"\nTu contrasena es: {nueva}")
print(f"Fortaleza: {fortaleza}")
historial.append((nueva, fortaleza))
print(f"Has generado {len(historial)} contrasenas.")
