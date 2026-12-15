#Tarea:
#El juego genera una pregunta aleatoria de 100 posibles y se la presenta al usuario. 
#La respuesta recibida se usa para una frase cómica a la final
#importar función 
import random

#hacer lista de preguntas 
preguntas = [
    "¿Qué hace un pez en el gimnasio?",
    "¿Por qué no se puede usar un paraguas en el mar?",
    "¿Qué le dice un semáforo a otro?",
    "¿Qué es lo que siempre está a tiempo?",
    "¿Qué animal se siente más orgulloso de su cola?",
    "¿Por qué el perro no puede jugar al fútbol?",
    "¿Qué es lo que tiene ojos y no puede ver?",
    "¿Qué es lo que se rompe cuando se dice su nombre?",
    "¿Qué es lo que siempre está en la puerta pero nunca entra?",
    "¿Qué es lo que tiene dientes pero no puede morder?"
    "¿Qué es lo que no tiene pies pero puede correr?"
]

#crear una variable que elija una pregunta aleatoria de la lista
eleccion = random.choice(preguntas)

print('Hola, bienvenido/a al juego de preguntas y respuestas. Aquí tienes tu pregunta: ')
usuario = input(eleccion + ' Acá tu respuesta: ')

#Acá se muestra el resultado final con la respuesta del usuario
print('Resultado final: Tu respuesta fue: ' , usuario, 'y la pregunta era: ', eleccion)
