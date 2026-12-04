# Generador-contrasenas-seguras
Autonomo 2 - Shirley Molina
## ¿Que hace mi programa?
Mi programa genera contrasenas seguras y aleatorias. El usuario elige cuantos caracteres quiere y si quiere mayusculas, numeros y simbolos. Despues el programa evalua si la contrasena es DEBIL, MEDIA o FUERTE.

## ¿Como se usa?
1. Descargar el archivo generador.py
2. Abrirlo en Visual Studio Code o ejecutarlo con: python generador.py
3. Responder las preguntas: longitud, mayusculas, numeros, simbolos
4. Copiar la contrasena generada

## Ejemplo
Cuantos caracteres quieres? (4-20): 12
Quieres mayusculas? (s/n): s
Quieres numeros? (s/n): s
Quieres simbolos? (s/n): s
Tu contrasena es: X9#mP2!qZ4k
Fortaleza: FUERTE

## ¿Que aprendi?
- Use `random.choice` para que cada contrasena sea diferente.
- Use `funciones` para organizar mi codigo: generar_contrasena y evaluar_fortaleza.
- Use `if` y `for` y `while` para validar y construir la contrasena.
- Use una `lista` llamada historial para guardar cuantas contrasenas genere.
- Aprendi por que una contrasena larga con simbolos es mas segura que una corta como "123456".

## Consejos de seguridad que aprendi
1. No usar tu nombre ni tu fecha de cumpleanos.
2. Usar mas de 12 caracteres.
3. Mezclar mayusculas, minusculas, numeros y simbolos.
4. No usar la misma contrasena para todo.
