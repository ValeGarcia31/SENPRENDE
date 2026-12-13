# Ejercicio 7: correos de Google (gmail.com) y los que no
# endswith(): https://www.w3schools.com/python/ref_string_endswith.asp
# Ciclo for:  https://www.w3schools.com/python/python_for_loops.asp

# función que recibe UN solo correo y dice si es de Google
def clasificar_correo(correo):
    # lower() convierte a minúsculas para que "GMAIL.COM" también cuente
    # endswith() revisa si el texto termina con "@gmail.com"
    if correo.lower().endswith('@gmail.com'):
        print(correo, 'Es de Google')
    else:
        print(correo, 'No es de Google')

# while True se repite sin parar hasta que se use break
while True:
    correo = input('Ingrese un correo - escriba \'fin\' para terminar: ')

    # si usted escribe "fin" (en mayúsculas o minúsculas), se sale del ciclo
    if correo.lower() == 'fin':
        break  # termina el while

    # si no escribió "fin", se clasifica ese correo de inmediato
    clasificar_correo(correo)