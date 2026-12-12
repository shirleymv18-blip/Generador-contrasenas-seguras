# Generador de Contraseñas Seguras - Proyecto Final

Proyecto final que genera contraseñas seguras, evalúa su fortaleza,
guarda el historial y lo guarda en un archivo.
## Integrante
- Shirley Johanna Molina Valencia
- Carrera: Ingeniería en Sistemas
- Materia: Lógica de Programación
- Docente: Lilian Aman Marlene Ramos
- Universidad Internacional del Ecuador - UIDE

## Fecha
12 de diciembre de 2026

## Objetivo del sistema
Desarrollar un sistema funcional que genere contraseñas seguras y personalizadas para proteger la información personal de los usuarios.

## ¿Qué hace?

1. Generar: Pide cuántos caracteres y qué nivel (1, 2 o 3) y crea una contraseña.
2. Historial: Muestra todas las contraseñas que se han generado.
3. Salir: Cierra el programa.

## Niveles

- Nivel 1: Solo letras
- Nivel 2: Letras + números
- Nivel 3: Letras + números + símbolos

## Fortaleza

El programa evalúa si la contraseña es Débil, Media o Fuerte,
según su largo, si tiene mayúsculas, minúsculas, números y símbolos.

## ¿Cómo se usa?

1. Descargar el archivo `generador.py`
2. Abrirlo con Python
3. Elegir una opción del menú: 1, 2 o 3

## Archivos

- `generador.py`: Código principal del proyecto
- `historial.txt`: Archivo donde se guardan las contraseñas generadas
- `README.md`: Descripción del proyecto

- ##  Versión con Ventanita (Tkinter)

También hice una versión con interfaz gráfica usando Tkinter.

Archivo: `generador_tkinter.py`

En esta versión puedes:
- Elegir el nivel de seguridad con botones
- Elegir cuántos caracteres quieres
- Copiar tu contraseña con un botón
- Ver tu contraseña en una ventanita, sin usar la consola
