# Ejercicio 2: convertir la frase a minúsculas y contar las vocales
# lower():https://www.w3schools.com/python/ref_string_lower.asp
# Ciclo for:https://www.w3schools.com/python/python_for_loops.asp
# Operador in: https://www.w3schools.com/python/python_operators_membership.asp

#función para contar las vocales de una frase
def contar_vocales(frase):
    frase = frase.lower() #se pasa a minúsculas para no tener que revisar mayúsculas
    vocales = 'aeiouáéíóú' #texto con todas las vocales que vamos a buscar
    contador = 0 #aquí se suman las vocales; empieza en 0

    for letra in frase: #recorre la frase letra por letra
        if letra in vocales: #"in" revisa si la letra está dentro de "aeiouáéíóú"
            contador = contador + 1 #si es vocal, se suma 1

    print('La frase tiene', contador, 'vocales')

#usted escribe la frase y se envía a la función
contar_vocales(input('Ingrese una frase: '))