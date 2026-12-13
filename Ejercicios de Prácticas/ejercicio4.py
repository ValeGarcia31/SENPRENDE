# Ejercicio 4: validar contraseña (letra, número y mínimo 8 caracteres)
# isalpha():  https://www.w3schools.com/python/ref_string_isalpha.asp
# isdigit():  https://www.w3schools.com/python/ref_string_isdigit.asp
# Booleanos:  https://www.w3schools.com/python/python_booleans.asp
# if / elif:  https://www.w3schools.com/python/python_if_elif.asp

#función que valida la contraseña según las reglas dadas
def validar_contrasena(contrasena):
    tiene_letra = False   #al inicio suponemos que no tiene letras
    posee_numero = False  #y que tampoco tiene números

    for caracter in contrasena:  #revisa cada caracter de la contraseña
        if caracter.isalpha():   #isalpha() es True si el caracter es una letra
            tiene_letra = True
        elif caracter.isdigit(): #isdigit() es True si el caracter es un número
            posee_numero = True

    #estos if le dicen a usted exactamente qué le falta a la contraseña
    if tiene_letra == False:
        print('Falta al menos una letra')
    if posee_numero == False:
        print('Falta al menos un número')
    if len(contrasena) < 8:  #len() cuenta los caracteres
        print('Debe tener al menos 8 caracteres')

    #"and" exige que se cumplan las tres condiciones al mismo tiempo
    if tiene_letra and posee_numero and len(contrasena) >= 8:
        print('Contraseña segura')
    else:
        print('Contraseña no segura')

# usted escribe la contraseña y se envía a la función
validar_contrasena(input('Ingrese una contraseña: '))