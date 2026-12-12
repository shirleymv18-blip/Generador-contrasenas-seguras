import tkinter as tk
import random
import string

historial = []

# Cargar historial que ya tenías
try:
    with open("historial.txt", "r") as archivo:
        for linea in archivo:
            historial.append(linea.strip())
except:
    pass

def evaluar_fortaleza(clave):
    puntaje = 0
    if len(clave) >= 8:
        puntaje += 1
    if len(clave) >= 12:
        puntaje += 1
    if any(c.islower() for c in clave):
        puntaje += 1
    if any(c.isupper() for c in clave):
        puntaje += 1
    if any(c.isdigit() for c in clave):
        puntaje += 1
    if any(c in string.punctuation for c in clave):
        puntaje += 1

    if puntaje <= 2:
        return "DÉBIL"
    elif puntaje <= 4:
        return "MEDIA"
    else:
        return "FUERTE"

def generar():
    try:
        largo = int(entrada_largo.get())
        if largo < 4 or largo > 20:
            resultado.config(text="El largo debe ser entre 4 y 20")
            return
    except:
        resultado.config(text="Escribe un número del 4 al 20")
        return

    nivel = var_nivel.get()

    if nivel == 1:
        caracteres = string.ascii_letters
    elif nivel == 2:
        caracteres = string.ascii_letters + string.digits
    else:
        caracteres = string.ascii_letters + string.digits + string.punctuation

    clave = "".join(random.choice(caracteres) for _ in range(largo))
    fortaleza = evaluar_fortaleza(clave)

    resultado.config(text=f"Contraseña: {clave}\nFortaleza: {fortaleza}")

    historial.append(clave)
    with open("historial.txt", "a") as archivo:
        archivo.write(clave + "\n")

def ver_historial():
    ventana_historial = tk.Toplevel(ventana)
    ventana_historial.title("Historial")
    ventana_historial.geometry("300x300")

    texto = tk.Label(ventana_historial, text="Historial de contraseñas:")
    texto.pack()

    for clave in historial:
        etiqueta = tk.Label(ventana_historial, text=clave)
        etiqueta.pack()

# Ventana principal
ventana = tk.Tk()
ventana.title("Generador Seguro de Contraseñas")
ventana.geometry("400x400")

titulo = tk.Label(ventana, text="Generador Seguro de Contraseñas", font=("Arial", 14, "bold"))
titulo.pack(pady=10)

etiqueta_largo = tk.Label(ventana, text="¿De qué largo? (4 a 20):")
etiqueta_largo.pack()

entrada_largo = tk.Entry(ventana)
entrada_largo.pack()

etiqueta_nivel = tk.Label(ventana, text="Elige el nivel:")
etiqueta_nivel.pack(pady=5)

var_nivel = tk.IntVar(value=3)
radio1 = tk.Radiobutton(ventana, text="Nivel 1: Solo letras", variable=var_nivel, value=1)
radio1.pack()
radio2 = tk.Radiobutton(ventana, text="Nivel 2: Letras + Números", variable=var_nivel, value=2)
radio2.pack()
radio3 = tk.Radiobutton(ventana, text="Nivel 3: Letras + Números + Símbolos", variable=var_nivel, value=3)
radio3.pack()

boton_generar = tk.Button(ventana, text="GENERAR", bg="green", fg="white", command=generar)
boton_generar.pack(pady=10)

resultado = tk.Label(ventana, text="", font=("Arial", 11))
resultado.pack()

boton_historial = tk.Button(ventana, text="Ver Historial", command=ver_historial)
boton_historial.pack(pady=10)

ventana.mainloop()
