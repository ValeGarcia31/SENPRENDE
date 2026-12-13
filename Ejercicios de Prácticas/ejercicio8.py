# Ejercicio 8: limpiar el texto y luego contar las palabras
# replace(): https://www.w3schools.com/python/ref_string_replace.asp
# split():   https://www.w3schools.com/python/ref_string_split.asp

#primera función: limpia el texto
def limpiar_texto(frase):
    frase = frase.lower()  # convierte todo a minúsculas
    frase = frase.replace(",", "")  # replace() cambia las comas por nada (las quita)
    print('Texto limpio:', frase)
    return frase  # return devuelve el texto limpio para usarlo fuera de la función

#segunda función: cuenta las palabras del texto ya limpio
def contar_palabras(texto_limpio):
    palabras = texto_limpio.split()  # split() separa el texto en una lista, cortando en cada espacio
    print('Cantidad de palabras:', len(palabras))  # len() cuenta cuántos elementos tiene la lista

#se piden los datos al usuario
texto = input('Ingrese una frase: ')  # el usuario escribe la frase
texto_limpio = limpiar_texto(texto)  # se guarda lo que devuelve la primera función
contar_palabras(texto_limpio)  # se envía ese texto a la segunda función