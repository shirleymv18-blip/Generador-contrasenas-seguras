import random
import string

# Lista donde se guarda el historial
historial = []

# Función que genera la contraseña
def generar_contrasena(longitud, nivel):
    if nivel == 1:
        caracteres = string.ascii_letters
    elif nivel == 2:
        caracteres = string.ascii_letters + string.digits
    else:
        caracteres = string.ascii_letters + string.digits + string.punctuation

    contrasena = ""
    for i in range(longitud):
        contrasena += random.choice(caracteres)
    return contrasena

# Función que evalúa que tan fuerte es la contraseña
def evaluar_fortaleza(contrasena):
    puntaje = 0
    if len(contrasena) >= 8:
        puntaje += 1
    if len(contrasena) >= 12:
        puntaje += 1
    if any(c.isupper() for c in contrasena):
        puntaje += 1
    if any(c.islower() for c in contrasena):
        puntaje += 1
    if any(c.isdigit() for c in contrasena):
        puntaje += 1
    if any(c in string.punctuation for c in contrasena):
        puntaje += 1

    if puntaje <= 2:
        return "Débil"
    elif puntaje <= 4:
        return "Media"
    else:
        return "Fuerte"

# Función que guarda el historial en un archivo
def guardar_historial():
    with open("historial.txt", "w") as archivo:
        for clave in historial:
            archivo.write(clave + "\n")

# MENÚ PRINCIPAL - se repite hasta que elijas Salir
while True:
    print("\n--- GENERADOR DE CONTRASEÑAS ---")
    print("1. Generar")
    print("2. Historial")
    print("3. Salir")
    opcion = input("Elige una opcion: ")

    if opcion == "1":
        try:
            longitud = int(input("Cuantos caracteres? "))
            if longitud < 4:
                print("La longitud debe ser de 4 o mas")
                continue
            nivel = int(input("Que nivel? 1, 2 o 3: "))
            if nivel < 1 or nivel > 3:
                print("El nivel debe ser 1, 2 o 3")
                continue

            clave = generar_contrasena(longitud, nivel)
            fortaleza = evaluar_fortaleza(clave)
            print("Tu clave es:", clave)
            print("Fortaleza:", fortaleza)

            historial.append(clave)
            guardar_historial()
        except ValueError:
            print("Por favor escribe solo numeros")

    elif opcion == "2":
        print("\n--- HISTORIAL ---")
        if len(historial) == 0:
            print("Todavia no hay claves generadas")
        else:
            for clave in historial:
                print(clave)

    elif opcion == "3":
        print("Saliendo...")
        break
    else:
        print("Opcion no valida, elige 1, 2 o 3")
