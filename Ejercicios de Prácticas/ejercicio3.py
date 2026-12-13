# Ejercicio 3: lista de nombres en mayúsculas y los de más de 6 letras
# Listas:https://www.w3schools.com/python/python_lists.asp
# append():https://www.w3schools.com/python/ref_list_append.asp
# len():https://www.w3schools.com/python/ref_func_len.asp
# Comparación:https://www.w3schools.com/python/python_operators_comparison.asp

#función donde se recibe un nombre y lo devuelve en mayúsculas
def convertir_a_mayuscula(nombre):
    return nombre.upper()  # upper() convierte el texto a mayúsculas

#función principal: procesa solo 1 nombre
def procesar_nombre(nombre):
    nombre_mayus = convertir_a_mayuscula(nombre)  # llama a la función convertir_a_mayuscula() y guarda el resultado en nombre_mayus
    print('Nombre:', nombre_mayus)

    if len(nombre_mayus) > 6:  #len() cuenta cuántas letras tiene el nombre
        print('El nombre', nombre_mayus, 'tiene más de 6 letras')
    else:
        print('El nombre', nombre_mayus, 'tiene 6 letras o menos')

#int() convierte a número entero lo que usted escribe
cantidad = int(input('¿Cuántos nombres desea ingresar? '))

#este for se repite tantas veces como usted indicó en "cantidad"
for i in range(cantidad):
    nombre = input('Ingrese un nombre: ')
    procesar_nombre(nombre)  #se procesa de inmediato, sin guardarlo en una lista