#Ejercicio 1: nombre en mayúsculas y verificar si empieza con M
#startswith(): https://www.w3schools.com/python/ref_string_startswith.asp

#función que recibe un nombre y lo devuelve en mayúsculas, además verifica si empieza con M
def nombre_con_m(nombre):
    nombre = nombre.upper()  #upper() convierte el texto a mayúsculas
    print('Nombre en mayúsculas:', nombre)

    #startswith("M") revisa si el texto comienza con la letra M
    if nombre.startswith('M'):
        print('El nombre', nombre, 'empieza con M')
    else:
        print('El nombre', nombre, 'no empieza con M')

#usted escribe el nombre y se envía directamente a la función
nombre_con_m(input('Ingrese un nombre: '))