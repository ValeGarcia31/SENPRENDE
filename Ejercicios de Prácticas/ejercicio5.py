# Ejercicio 5: aprobó, reprobó o abandonó + función anidada con el índice
# Reglas: de 1 a 59 abandonó, si es 70 o más aprobó, el resto reprobó)
# range():https://www.w3schools.com/python/python_range.asp
# Operadores lógicos (and): https://www.w3schools.com/python/python_operators_logical.asp
# Función dentro de otra función: https://www.w3schools.com/python/python_scope.asp

# recibe 1 nota y la posición (índice) del estudiante
def evaluar_calificacion(nota, indice):

    # función anidada: está definida dentro de otra función
    # solo se puede usar dentro de evaluar_calificacion
    def mostrar_indice(i):
        print('Estudiante en el índice', i)

    mostrar_indice(indice)  # llama a la función anidada

    # "and" exige que se cumplan las dos condiciones a la vez
    if nota > 0 and nota < 60:
        print('Nota', nota, '-> abandonó')
    elif nota >= 70:  # si no entró al if anterior, se revisa esta condición
        print('Nota', nota, '-> aprobó')
    else:  # lo que queda (0, o de 60 a 69) se considera reprobado
        print('Nota', nota, '-> reprobó')


cantidad = int(input("¿Cuántos estudiantes desea evaluar? "))

# la variable i del for funciona como el índice del estudiante (0, 1, 2...)
for i in range(cantidad):
    nota = int(input("Ingrese la nota del estudiante: "))
    evaluar_calificacion(nota, i)  # se envía la nota y su índice