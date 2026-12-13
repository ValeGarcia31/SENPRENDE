# Ejercicio 6: pedir palabras hasta escribir la palabra clave para salir
# Ciclo while: https://www.w3schools.com/python/python_while_loops.asp
# break:https://www.w3schools.com/python/ref_keyword_break.asp

# función de apoyo: convierte una palabra a mayúsculas
def a_mayusculas(palabra):
    return palabra.upper()

def repetir_palabras():
    palabra_clave = 'salir'  # palabra que usted debe escribir para terminar

    while True:  # ciclo infinito: solo se detiene con break
        palabra = input('Escriba una palabra (\'salir\' para terminar): ')

        # lower() permite que "SALIR" o "Salir" también funcionen
        if palabra.lower() == palabra_clave:
            print('Programa finalizado')
            break  # sale del ciclo while

        # si no escribió la palabra clave, se muestra en mayúsculas
        # y el ciclo vuelve a empezar
        print('Resultado:', a_mayusculas(palabra))

repetir_palabras()