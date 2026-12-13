# Guía de Python para principiantes

*Variables, tipos de datos, operadores, texto, listas, condicionales, bucles y funciones, con ejemplos y los errores que más confunden.*

## Cómo usar esta guía

Copia cada ejemplo en un archivo `.py` de VS Code, ejecútalo y **modifícalo** para ver qué cambia. Los comentarios con `#` indican lo que debería aparecer en pantalla. Leer no basta: la lógica se entrena escribiendo código, equivocándose y corrigiendo.

Todos los ejemplos usan comillas simples `'` para el texto. En Python son iguales a las dobles `"`, pero así el código queda más limpio.

## 1. Mostrar información con print()

```python
print('Hola')                    # Hola
print('Edad:', 20)               # Edad: 20 (separa con un espacio)
print('a', 'b', 'c', sep='-')    # a-b-c
print('Fin', end='!')            # no salta de línea al terminar
print(' listo')                  # Fin! listo
print()                          # imprime una línea en blanco
```

Detalles que se pasan por alto:

- Lo que va entre comillas es texto literal. Lo que va sin comillas se interpreta como variable o número. `print(edad)` muestra el valor guardado; `print('edad')` muestra la palabra «edad».
- Puedes imprimir varios valores separados por coma sin convertirlos a texto. Python pone un espacio entre ellos.
- `sep` cambia el separador y `end` cambia lo que se imprime al final (por defecto, un salto de línea).

## 2. Variables

Una variable es un nombre que apunta a un valor guardado en memoria.

```python
nombre = 'Vale'
edad = 20
estatura = 1.65
estudia = True
```

**Detalles importantes:**

1. **El `=` asigna, no compara.** Se lee «guarda lo de la derecha en el nombre de la izquierda». Primero se calcula el lado derecho y luego se guarda.
2. **Python lee de arriba hacia abajo.** Si usas una variable antes de crearla, da `NameError`.
3. **Mayúsculas y minúsculas importan:** `edad` y `Edad` son dos variables distintas.
4. **Una variable puede cambiar de valor, e incluso de tipo:**

```python
x = 10
x = 'ahora soy texto'
print(x)   # ahora soy texto
```

5. **Reglas de nombres:** solo letras, números y `_`; no pueden empezar con número; evita tildes, `ñ` y espacios; no uses palabras reservadas (`if`, `for`, `while`, `def`, `True`...). La convención es `snake_case`: `mi_nombre`, `total_compra`.
6. **Usa nombres que expliquen qué guardan.** `precio_final` se entiende; `x2` no.

```python
1nombre = 'Vale'     # ERROR: empieza con número
mi-nombre = 'Vale'   # ERROR: el guion se lee como resta
mi nombre = 'Vale'   # ERROR: espacio
```

**Actualizar una variable usando su propio valor** es muy común, sobre todo en bucles:

```python
contador = 0
contador = contador + 1   # primero calcula 0 + 1, luego guarda
print(contador)           # 1
```

**Asignación múltiple e intercambio:**

```python
a, b = 3, 7
print(a, b)    # 3 7
a, b = b, a    # intercambia los valores
print(a, b)    # 7 3
```

**Copiar una variable numérica o de texto copia el valor:**

```python
x = 5
y = x
x = 10
print(y)   # 5, y no cambió
```

## 3. Tipos de datos

| Tipo | Qué guarda | Ejemplos |
| --- | --- | --- |
| `int` | números enteros | `7`, `-3`, `0` |
| `float` | números decimales | `3.14`, `-0.5`, `2.0` |
| `str` | texto | `'hola'`, `'25'` |
| `bool` | verdadero o falso | `True`, `False` |
| `list` | colección ordenada | `[1, 2, 3]` |

```python
print(type(7))         # <class 'int'>
print(type(3.14))      # <class 'float'>
print(type('hola'))    # <class 'str'>
print(type(True))      # <class 'bool'>
print(type([1, 2]))    # <class 'list'>
```

**Detalle clave:** `'25'` (con comillas) es texto, `25` es número. Se ven parecidos pero se comportan distinto.

### Conversión de tipos

```python
print(int('25') + 5)          # 30
print(int(3.9))               # 3 (corta los decimales, NO redondea)
print(round(3.9))             # 4 (este sí redondea)
print(float('2.5'))           # 2.5
print(str(100) + ' pesos')    # 100 pesos
print(bool(0), bool(7), bool(''), bool('hola'))   # False True False True
```

### Errores clásicos con tipos

```python
print('5' + 5)        # TypeError: no se suma texto con número
print('5' + '5')      # 55 (con textos, + los une)
print(5 + 5)          # 10
print('ja' * 3)       # jajaja (texto * número repite)
print(int('3.5'))     # ValueError: int() no acepta decimales en texto
print(int(float('3.5')))   # 3 (primero float, luego int)
print(int('hola'))    # ValueError
```

Otro detalle: la división `/` siempre devuelve `float`, aunque sea exacta: `10 / 2` da `5.0`, no `5`.

## 4. Operadores aritméticos

```python
print(7 + 2)     # 9     suma
print(7 - 2)     # 5     resta
print(7 * 2)     # 14    multiplicación
print(7 / 2)     # 3.5   división normal
print(7 // 2)    # 3     división entera (descarta decimales)
print(7 % 2)     # 1     residuo (módulo)
print(7 ** 2)    # 49    potencia
```

### El residuo `%` es una herramienta de lógica

```python
numero = 14
print(numero % 2 == 0)    # True: es par
print(numero % 5 == 0)    # False: no es múltiplo de 5

# Separar dígitos
n = 1234
print(n % 10)     # 4   (último dígito)
print(n // 10)    # 123 (el número sin el último dígito)
```

### Cuidado con `//` y negativos

`//` redondea siempre hacia abajo, no hacia cero:

```python
print(7 // 2)     # 3
print(-7 // 2)    # -4, no -3
```

### Precedencia (qué se calcula primero)

Primero `**`, luego `*`, `/`, `//`, `%`, y al final `+` y `-`. Los paréntesis mandan sobre todo.

```python
print(2 + 3 * 4)       # 14
print((2 + 3) * 4)     # 20
print(2 ** 3 ** 2)     # 512 (la potencia se evalúa de derecha a izquierda)
print(-2 ** 2)         # -4 (se calcula 2**2 y luego se niega)
print((-2) ** 2)       # 4
```

Si dudas del orden, usa paréntesis. Nadie se molesta por paréntesis de más.

### Operadores abreviados

```python
puntos = 10
puntos += 5     # puntos = puntos + 5 → 15
puntos -= 3     # 12
puntos *= 2     # 24
puntos //= 5    # 4
puntos %= 3     # 1
puntos **= 3    # 1
```

### Detalles numéricos que sorprenden

```python
print(0.1 + 0.2)              # 0.30000000000000004
print(round(0.1 + 0.2, 2))    # 0.3
print(round(2.5), round(3.5)) # 2 4 (Python redondea .5 al par más cercano)
print(5 / 0)                  # ZeroDivisionError
```

El primer caso no es un error de Python: las computadoras guardan los decimales de forma aproximada. Por eso, **no compares decimales con `==`**; redondea antes.

## 5. Operadores de comparación y lógicos

### Comparación (siempre devuelven `True` o `False`)

```python
a, b = 5, 8
print(a == b)    # False  igual
print(a != b)    # True   distinto
print(a < b)     # True
print(a >= 5)    # True
```

**El error número uno:** usar `=` donde va `==`.

```python
if a = 5:     # ERROR de sintaxis: eso asigna
if a == 5:    # correcto: compara
```

**Comparar tipos distintos:**

```python
print(5 == '5')       # False: número vs texto
print(5 == 5.0)       # True
print('a' == 'A')     # False: distingue mayúsculas
print('10' < '9')     # True: el texto se compara letra por letra, no por valor
print(10 < 9)         # False
```

**Comparación encadenada** (muy cómoda y poco usada):

```python
edad = 25
print(18 <= edad < 30)    # True, equivale a 18 <= edad and edad < 30
```

### Operadores lógicos: `and`, `or`, `not`

- `and`: es `True` solo si **ambas** condiciones son `True`.
- `or`: es `True` si **al menos una** es `True`.
- `not`: invierte el valor.

```python
edad = 20
tiene_carnet = True

print(edad >= 18 and tiene_carnet)    # True
print(edad < 18 or tiene_carnet)      # True
print(not tiene_carnet)               # False
print(not (edad > 30))                # True
```

Tabla de verdad rápida:

| A | B | A and B | A or B |
| --- | --- | --- | --- |
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

**Precedencia:** primero `not`, luego `and`, luego `or`. Usa paréntesis para dejar clara tu intención:

```python
print(True or False and False)      # True (se evalúa False and False primero)
print((True or False) and False)    # False
```

### El error más común con `or`

```python
opcion = 3
if opcion == 1 or 2:          # SIEMPRE es verdadero, aunque no lo parezca
    print('entró')

if opcion == 1 or opcion == 2:    # correcto: compara cada lado completo
    print('entró')

if opcion in (1, 2):              # otra forma correcta y más corta
    print('entró')
```

Python lee `opcion == 1 or 2` como `(opcion == 1) or (2)`, y el número `2` cuenta como verdadero.

### Valores «verdaderos» y «falsos»

En una condición, estos valores cuentan como **falsos**: `0`, `0.0`, `''` (texto vacío), `[]` (lista vacía), `None` y `False`. Todo lo demás cuenta como verdadero.

```python
nombre = ''
if nombre:
    print('hay nombre')
else:
    print('está vacío')   # esto se imprime
```

### Operadores `in` y `not in`

```python
print('o' in 'hola')               # True
print('z' not in 'hola')           # True
print(3 in [1, 2, 3])              # True
```

### Cortocircuito

Con `and`, si el primer lado es `False`, Python ni mira el segundo. Con `or`, si el primero es `True`, tampoco. Esto sirve para evitar errores:

```python
x = 0
print(x != 0 and 10 / x > 1)   # False, y no hay error de división por cero
```

## 6. Texto (cadenas)

### Crear, unir y repetir

```python
saludo = 'Hola'
nombre = 'Vale'
print(saludo + ' ' + nombre)    # Hola Vale
print('-' * 20)                 # --------------------
print('''Texto
de varias
líneas''')
```

### Longitud con `len()`

```python
print(len('Python'))    # 6
print(len('hola mundo')) # 10 (el espacio cuenta)
print(len(''))           # 0
```

### Índices: cada letra tiene una posición, y se empieza a contar desde 0

```
 P   y   t   h   o   n
 0   1   2   3   4   5     índices positivos
-6  -5  -4  -3  -2  -1     índices negativos (desde el final)
```

```python
palabra = 'Python'
print(palabra[0])     # P
print(palabra[5])     # n
print(palabra[-1])    # n (la última)
print(palabra[-2])    # o
print(palabra[6])     # IndexError: no existe esa posición
```

La última posición válida siempre es `len(texto) - 1`.

### Rebanadas (slicing): `texto[inicio:fin]`

La regla que más confunde: **el inicio se incluye, el fin NO se incluye.**

```python
feedback = 'Excelente clase, el profesor explica muy bien'
```

Las primeras posiciones de ese texto son:

```
 E  x  c  e  l  e  n  t  e     c  l  a  s  e  ,
 0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
```

```python
print(feedback[0:13])    # Excelente cla (posiciones 0 a 12; la 13 no entra)
print(feedback[0:9])     # Excelente
print(feedback[10:15])   # clase
print(feedback[:9])      # Excelente (si omites el inicio, empieza en 0)
print(feedback[10:])     # desde la posición 10 hasta el final
print(feedback[-4:])     # bien (los últimos 4 caracteres)
print(feedback[:])       # copia completa
```

**Con paso** `[inicio:fin:paso]`:

```python
print('abcdefgh'[::2])     # aceg (de 2 en 2)
print('abcdefgh'[1::2])    # bdfh
print('hola'[::-1])        # aloh (al revés, útil para palíndromos)
```

**Dato útil:** un índice fuera de rango da error, pero una rebanada fuera de rango no:

```python
print('hola'[10])      # IndexError
print('hola'[0:100])   # hola (sin error)
```

**Ejemplo práctico: acortar un comentario largo**

```python
if len(feedback) > 13:
    resumen = feedback[0:13] + '...'
else:
    resumen = feedback
print(resumen)    # Excelente cla...
```

### Las cadenas son inmutables

No puedes cambiar una letra directamente; creas un texto nuevo:

```python
palabra = 'Python'
palabra[0] = 'J'                 # TypeError
palabra = 'J' + palabra[1:]      # Jython
```

### Métodos de texto

Un método se escribe con punto: `texto.metodo()`. **Ninguno modifica el texto original; devuelven uno nuevo.** Si quieres conservar el resultado, guárdalo en una variable.

```python
frase = '  Hola Mundo  '
print(frase.lower())      #   hola mundo
print(frase.upper())      #   HOLA MUNDO
print(frase.strip())      # Hola Mundo (quita espacios de ambos lados)
print(frase.lstrip())     # quita solo a la izquierda
print(frase.rstrip())     # quita solo a la derecha
print(frase)              #   Hola Mundo   (el original no cambió)

frase = frase.strip()     # así sí se guarda el cambio
```

Otros métodos muy usados:

```python
t = 'python es genial y python es divertido'
print(t.title())                  # Python Es Genial Y Python Es Divertido
print(t.capitalize())             # Python es genial y python es divertido
print(t.replace('python', 'Java'))   # Java es genial y Java es divertido
print(t.count('python'))          # 2
print(t.startswith('python'))     # True
print(t.endswith('divertido'))    # True
```

**Verificar contenido:**

```python
print('2024'.isdigit())    # True: solo dígitos
print('20a4'.isdigit())    # False
print('hola'.isalpha())    # True: solo letras
print('hola1'.isalpha())   # False
```

`isdigit()` es ideal para validar antes de convertir con `int()`.

### `find()`: buscar dónde está algo

`find()` devuelve la posición de la **primera** coincidencia, y `-1` si no la encuentra.

```python
feedback = 'Excelente clase, el profesor explica muy bien'
print(feedback.find('clase'))       # 10
print(feedback.find('profesor'))    # 18
print(feedback.find('python'))      # -1 (no está)
print(feedback.find('e'))           # 3 (solo la primera)
print(feedback.find('e', 4))        # 5 (empieza a buscar desde la posición 4)
```

Combinado con rebanadas es muy poderoso:

```python
coma = feedback.find(',')           # 15
primera_parte = feedback[:coma]
print(primera_parte)                # Excelente clase

if feedback.find('profesor') != -1:
    print('Menciona al profesor')
```

Cuidado: como `find` devuelve `-1` cuando no encuentra, **no uses** `if feedback.find('x'):`, porque `-1` cuenta como verdadero y `0` (si está al inicio) cuenta como falso. Para saber si algo está, usa `in`:

```python
if 'profesor' in feedback:
    print('Menciona al profesor')
```

### Separar y unir: `split()` y `join()`

```python
frase = 'manzana,pera,uva'
frutas = frase.split(',')
print(frutas)                  # ['manzana', 'pera', 'uva']
print('Ana López'.split())     # ['Ana', 'López'] (sin argumento separa por espacios)
print(' - '.join(frutas))      # manzana - pera - uva
```

### f-strings: insertar variables en texto

```python
nombre = 'Vale'
edad = 20
precio = 12.5
print(f'Hola {nombre}, tienes {edad} años')   # Hola Vale, tienes 20 años
print(f'Doble de tu edad: {edad * 2}')        # puedes hacer cuentas dentro
print(f'Precio: {precio:.2f}')                # Precio: 12.50 (2 decimales)
```

La `f` antes de las comillas es obligatoria; sin ella las llaves se imprimen tal cual.

### Caracteres especiales

```python
print('Línea 1\nLínea 2')    # \n salta de línea
print('Col1\tCol2')           # \t es una tabulación
print('Dijo: \'hola\'')       # \' permite usar comilla dentro del texto
print("It's fácil")           # o usa comillas dobles por fuera
```

## 7. Entrada del usuario con input()

`input()` pausa el programa, espera a que la persona escriba algo y pulse Enter. **Siempre devuelve texto (`str`)**, aunque se escriba un número.

```python
nombre = input('¿Cómo te llamas? ')
print(f'Hola, {nombre}')

edad = input('Edad: ')     # si escribes 20, edad vale '20' (texto)
print(edad + 1)            # TypeError

edad = int(input('Edad: '))        # convierte a entero
precio = float(input('Precio: '))  # convierte a decimal
print(edad + 1)
```

**Detalles:**

- Si la persona escribe `abc` y tú haces `int()`, el programa se cae con `ValueError`. Puedes validar antes con `isdigit()`:

```python
dato = input('Escribe un número: ').strip()
if dato.isdigit():
    print(int(dato) * 2)
else:
    print('Eso no es un número entero positivo')
```

- `isdigit()` devuelve `False` para `'-5'` y para `'3.5'`, porque el signo y el punto no son dígitos.
- `.strip()` quita espacios accidentales al inicio o al final.
- Para comparar texto sin importar mayúsculas, convierte primero: `respuesta = input('¿Sigues? (si/no) ').lower()`.

**Ejemplo completo:**

```python
nombre = input('Nombre: ')
nota1 = float(input('Primera nota: '))
nota2 = float(input('Segunda nota: '))
promedio = (nota1 + nota2) / 2
print(f'{nombre}, tu promedio es {promedio:.1f}')
```

Fíjate en los paréntesis de `(nota1 + nota2) / 2`. Sin ellos se calcularía `nota1 + (nota2 / 2)`.

## 8. Listas (arreglos)

Una lista guarda varios valores en orden, con un solo nombre.

```python
frutas = ['manzana', 'pera', 'uva']
mezcla = ['Vale', 20, 1.65, True]   # pueden mezclar tipos
vacia = []

print(len(frutas))       # 3
print(frutas[0])         # manzana (empieza en 0)
print(frutas[-1])        # uva (la última)
print(frutas[3])         # IndexError: no existe
print(frutas[0:2])       # ['manzana', 'pera'] (el final NO se incluye)
print(frutas[1:])        # ['pera', 'uva']
print(frutas[::-1])      # ['uva', 'pera', 'manzana']
```

Las rebanadas funcionan igual que en el texto. A diferencia del texto, **las listas sí se pueden modificar**:

```python
frutas[1] = 'kiwi'
print(frutas)    # ['manzana', 'kiwi', 'uva']
```

### Métodos principales

```python
nums = [10, 20, 30]

nums.append(40)          # agrega UN elemento al final → [10, 20, 30, 40]
nums.insert(1, 15)       # insert(posición, valor) → [10, 15, 20, 30, 40]
nums.extend([50, 60])    # agrega varios al final
nums.remove(15)          # elimina el PRIMER 15 que encuentre (ValueError si no está)
ultimo = nums.pop()      # quita y devuelve el último → 60
nums.pop(0)              # quita el de la posición 0 → 10
del nums[0]              # otra forma de borrar por posición

print(nums.index(30))    # posición del primer 30
print(nums.count(30))    # cuántas veces aparece
print(30 in nums)        # True
print(len(nums), sum(nums), max(nums), min(nums))
```

**Confusión frecuente entre `append` y `extend`:**

```python
a = [1, 2]
a.append([3, 4])
print(a)       # [1, 2, [3, 4]] (una lista dentro de otra)

b = [1, 2]
b.extend([3, 4])
print(b)       # [1, 2, 3, 4]
```

### Ordenar

```python
notas = [8, 3, 9, 1]
notas.sort()                  # ordena la misma lista
print(notas)                  # [1, 3, 8, 9]
notas.sort(reverse=True)      # de mayor a menor

original = [8, 3, 9, 1]
nueva = sorted(original)      # crea una lista nueva, no toca la original
```

**Error típico:** `sort()` modifica la lista y **devuelve `None`**.

```python
notas = [3, 1, 2]
notas = notas.sort()
print(notas)    # None, ¡perdiste la lista!
```

Otro detalle: al ordenar texto, las mayúsculas van antes que las minúsculas. Para evitarlo: `palabras.sort(key=str.lower)`.

### Copiar una lista: el error más traicionero

```python
a = [1, 2, 3]
b = a              # NO copia: ambos nombres apuntan a la misma lista
b.append(4)
print(a)           # [1, 2, 3, 4] ¡a también cambió!

c = a.copy()       # esto sí crea una copia independiente (también sirve a[:])
c.append(5)
print(a)           # [1, 2, 3, 4]
print(c)           # [1, 2, 3, 4, 5]
```

Con números y texto (`y = x`) no pasaba, porque esos valores no se pueden modificar. Con listas sí.

### Listas y texto

```python
palabras = 'hola que tal'.split()    # ['hola', 'que', 'tal']
print(' '.join(palabras))            # hola que tal
```

## 9. Condicionales: if, elif, else

Un `if` ejecuta un bloque **solo si** la condición es verdadera.

```python
edad = 17

if edad >= 18:
    print('Eres mayor de edad')
else:
    print('Eres menor de edad')
```

**Tres cosas que no puedes olvidar:**

1. Los **dos puntos** `:` al final de `if`, `elif` y `else`.
2. La **indentación** (4 espacios) de las líneas que pertenecen al bloque. Cuando vuelves al margen izquierdo, el bloque termina.
3. `else` **no lleva condición**. Es el «en cualquier otro caso».

```python
if edad >= 18:
    print('Pasa')
    print('Bienvenida')    # también pertenece al if
print('Esto se imprime siempre')   # fuera del if
```

### elif: varias opciones excluyentes

Python revisa de arriba hacia abajo y **ejecuta solo el primer bloque cuya condición sea verdadera**. Luego se salta el resto.

```python
nota = 85

if nota >= 90:
    print('Excelente')
elif nota >= 70:
    print('Bueno')
elif nota >= 60:
    print('Regular')
else:
    print('Reprobado')
# imprime: Bueno
```

**El orden importa.** Este código está mal:

```python
nota = 95
if nota >= 70:
    print('Bueno')
elif nota >= 90:
    print('Excelente')    # nunca se ejecuta: con 95 ya entró al primero
```

Regla práctica: ordena las condiciones de la más específica a la más general.

### if separados vs if/elif

```python
n = 15

# Dos if: se evalúan los dos
if n > 10:
    print('mayor que 10')
if n > 5:
    print('mayor que 5')
# imprime las dos líneas

# if/elif: solo entra a uno
if n > 10:
    print('mayor que 10')
elif n > 5:
    print('mayor que 5')
# imprime solo la primera
```

### Combinar condiciones

```python
edad = 25
tiene_boleto = True

if edad >= 18 and tiene_boleto:
    print('Puede entrar')

mes = 7
if mes == 12 or mes == 1 or mes == 2:
    print('Invierno')

if mes in (12, 1, 2):          # equivalente y más corto
    print('Invierno')
```

### Condicionales anidados

```python
usuario = 'vale'
clave = '1234'

if usuario == 'vale':
    if clave == '1234':
        print('Acceso concedido')
    else:
        print('Clave incorrecta')
else:
    print('Usuario no existe')
```

Si el anidado se vuelve difícil de leer, muchas veces puedes simplificarlo con `and`.

### Ejemplos clásicos de lógica

```python
# Año bisiesto: divisible por 4, salvo los de 100, excepto los de 400
anio = 2024
if (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0:
    print('Bisiesto')

# Mayor de tres números
a, b, c = 7, 12, 9
if a >= b and a >= c:
    mayor = a
elif b >= c:
    mayor = b
else:
    mayor = c
print(mayor)    # 12
```

### Detalles finales

- No hace falta escribir `if esta_activo == True:`. Basta con `if esta_activo:`. Y para lo contrario: `if not esta_activo:`.
- Forma abreviada (operador ternario): `estado = 'mayor' if edad >= 18 else 'menor'`.
- Para dejar un bloque vacío mientras construyes tu programa, escribe `pass`.

## 10. Ciclo while

`while` repite un bloque **mientras la condición sea verdadera**. Todo `while` tiene tres piezas:

1. **Inicializar** la variable que controla el ciclo.
2. **Condición** que se revisa antes de cada vuelta.
3. **Actualizar** la variable dentro del bloque.

```python
contador = 1                 # 1. inicializar
while contador <= 5:         # 2. condición
    print(contador)
    contador += 1            # 3. actualizar
print('Fin')                 # 1 2 3 4 5 Fin
```

**Bucle infinito:** si olvidas actualizar la variable, la condición nunca cambia y el programa no termina. Para detenerlo en la terminal, pulsa `Ctrl + C`.

```python
n = 1
while n <= 5:
    print(n)      # falta n += 1 → se imprime 1 para siempre
```

### Acumuladores y contadores

```python
suma = 0
n = 1
while n <= 100:
    suma += n
    n += 1
print(suma)    # 5050
```

### Ciclos controlados por el usuario

```python
# Repetir hasta recibir una respuesta válida
clave = ''
while clave != 'python':
    clave = input('Clave: ')
print('Correcto')

# Sumar números hasta escribir 0
total = 0
numero = int(input('Número (0 para terminar): '))
while numero != 0:
    total += numero
    numero = int(input('Número (0 para terminar): '))
print(f'Total: {total}')
```

Observa que el segundo ejemplo pide el número **antes** del ciclo y **al final** de cada vuelta. Es un patrón muy común.

### break y continue

- `break` termina el ciclo de inmediato.
- `continue` salta a la siguiente vuelta, ignorando lo que queda del bloque.

```python
# while True con break: se repite hasta que tú decidas salir
while True:
    opcion = input('1) Saludar  2) Salir: ')
    if opcion == '1':
        print('Hola')
    elif opcion == '2':
        break
    else:
        print('Opción no válida')
print('Adiós')
```

Cuidado con `continue` en un `while`: si va **antes** de la línea que actualiza la variable, creas un bucle infinito.

```python
i = 0
while i < 5:
    if i == 2:
        continue    # i nunca sube de 2 → bucle infinito
    i += 1
```

### Ejemplo: máximo de intentos

```python
intentos = 0
while intentos < 3:
    clave = input('Clave: ')
    if clave == 'python':
        print('Bienvenida')
        break
    intentos += 1
else:
    print('Sin intentos')   # el else de while corre si NO hubo break
```

## 11. Ciclo for

`for` recorre una secuencia elemento por elemento. Úsalo cuando sabes **cuántas veces** repetir o **qué** recorrer.

```python
frutas = ['manzana', 'pera', 'uva']
for fruta in frutas:
    print(fruta)

for letra in 'hola':
    print(letra)    # h, o, l, a, una por línea
```

La variable (`fruta`, `letra`) la nombras tú; toma el valor de cada elemento en cada vuelta.

### range()

```python
for i in range(5):          # 0, 1, 2, 3, 4  (empieza en 0, NO incluye el 5)
    print(i)

for i in range(1, 6):       # 1, 2, 3, 4, 5  (el final no se incluye)
    print(i)

for i in range(0, 11, 2):   # 0, 2, 4, 6, 8, 10  (de 2 en 2)
    print(i)

for i in range(10, 0, -1):  # 10, 9, 8 ... 1  (cuenta regresiva)
    print(i)
```

La regla es la misma que en las rebanadas: **el final nunca se incluye**. Para llegar hasta 10, escribe `range(1, 11)`.

### Recorrer con posición

```python
nombres = ['Ana', 'Luis', 'Sofía']

for i in range(len(nombres)):
    print(i, nombres[i])

for i, nombre in enumerate(nombres):     # forma más limpia
    print(i, nombre)

for i, nombre in enumerate(nombres, 1):  # empezar a contar desde 1
    print(f'{i}. {nombre}')
```

### Patrones que se repiten siempre

```python
# Sumar
suma = 0
for n in range(1, 101):
    suma += n
print(suma)    # 5050

# Contar cuántos cumplen algo
vocales = 0
for letra in 'programacion':
    if letra in 'aeiou':
        vocales += 1
print(vocales)    # 5

# Buscar el mayor
notas = [7, 9, 4, 10, 6]
mayor = notas[0]
for n in notas:
    if n > mayor:
        mayor = n
print(mayor)    # 10

# Construir una lista nueva
cuadrados = []
for n in range(1, 6):
    cuadrados.append(n ** 2)
print(cuadrados)    # [1, 4, 9, 16, 25]
```

Fíjate en que `suma`, `vocales` y `cuadrados` se crean **antes** del ciclo. Si los creas dentro, se reinician en cada vuelta.

### break y continue en for

```python
for n in range(1, 8):
    if n == 3:
        continue    # salta el 3
    if n == 6:
        break       # termina el ciclo
    print(n)        # 1 2 4 5
```

### for anidados

Por cada vuelta del ciclo de afuera, el de adentro corre completo.

```python
for fila in range(1, 5):
    print('*' * fila)
# *
# **
# ***
# ****

for i in range(1, 4):
    for j in range(1, 4):
        print(f'{i} x {j} = {i * j}')
```

### ¿for o while?

- **for**: sabes qué recorrer o cuántas veces repetir.
- **while**: repites hasta que ocurra algo y no sabes cuántas vueltas serán (una contraseña correcta, el usuario escribe `0`...).

**Cuidado:** no agregues ni quites elementos de una lista mientras la recorres con `for`; da resultados raros. Crea una lista nueva en su lugar.

### Cómo identificar si necesitas while o for

La pregunta clave es: **¿puedo saber, antes de empezar el ciclo, cuántas vueltas dará o qué elementos voy a recorrer?** Si la respuesta es sí, usa `for`. Si depende de algo que ocurre mientras el programa corre, usa `while`.

Hazte estas tres preguntas en orden:

1. **¿Tengo una colección que recorrer** (una lista, un texto, un rango de números)? Entonces `for`.
2. **¿Puedo decir «repite N veces» con un número que ya conozco?** Entonces `for` con `range(N)`.
3. **¿El enunciado dice «hasta que…» o «mientras…» y no sé cuándo ocurrirá?** Entonces `while`.

**Palabras del enunciado que delatan el ciclo:**

| El enunciado dice… | Ciclo | Por qué |
| --- | --- | --- |
| «Para cada…», «recorre…», «por cada elemento» | `for` | Hay una colección definida |
| «Del 1 al 100», «los primeros 10», «5 veces» | `for` | La cantidad se conoce de antemano |
| «Imprime cada letra de una palabra» | `for` | Recorres un texto |
| «Hasta que el usuario escriba 0 / fin / salir» | `while` | Depende de lo que escriba la persona |
| «Pide la clave hasta que sea correcta» | `while` | No sabes cuántos intentos tomará |
| «Mientras haya saldo / el número sea mayor a 1» | `while` | La condición cambia durante el proceso |
| «Menú que se repite hasta elegir salir» | `while` | Termina cuando la persona decida |

**Un malentendido común:** «saber cuántas vueltas» no significa conocer el número de memoria. Si tienes una lista, el ciclo `for` sigue siendo el correcto aunque no sepas cuántos elementos tiene, porque Python lo calcula por ti (`len(lista)`). Lo que importa es que la cantidad quede definida **antes** de empezar.

**Cuando los dos sirven, prefiere `for`.** Es más corto y no corre el riesgo de olvidar la línea que actualiza el contador y crear un bucle infinito.

```python
# Mismo problema, dos formas: imprimir del 1 al 5
for i in range(1, 6):
    print(i)

i = 1
while i <= 5:
    print(i)
    i += 1
```

**Casos donde solo encaja `while`:**

```python
# No sabes cuántas veces se equivocará la persona
clave = ''
while clave != 'python':
    clave = input('Clave: ')

# No sabes de antemano cuántas divisiones harás
n = 100
veces = 0
while n > 1:
    n = n // 2
    veces += 1
print(veces)    # 6
```

**Casos donde encaja `for`:**

```python
# Hay una lista que recorrer
for nombre in ['Ana', 'Luis', 'Sofía']:
    print(f'Hola, {nombre}')

# Se sabe que son 5 notas
total = 0
for i in range(5):
    total += float(input(f'Nota {i + 1}: '))
print(total / 5)
```

**Prueba rápida:** decide el ciclo de cada enunciado antes de ver la respuesta.

| Enunciado | Ciclo |
| --- | --- |
| Pide 5 nombres y guárdalos en una lista | `for` (son 5) |
| Pide nombres hasta que se escriba `fin` | `while` |
| Calcula el factorial de un número `n` | `for` (va de 1 a `n`) |
| Repite una pregunta hasta que la respuesta sea sí o no | `while` |
| Cuenta cuántas vocales tiene una palabra | `for` (recorres letras) |
| Pide un número positivo y repite si escribe uno negativo | `while` |

**Dos combinaciones útiles que no debes confundir:**

- `while True` con `break` adentro: se usa cuando la condición de salida se descubre a mitad del bloque (por ejemplo, justo después de pedir un dato).
- `for` con `break` adentro: se usa cuando recorres una colección pero quieres detenerte al encontrar lo que buscabas (el primer número par, por ejemplo).

Si no te decides, escribe la frase «repite \_\_\_» en español. Si la completas con «para cada…» o «N veces», es `for`; si la completas con «hasta que…» o «mientras…», es `while`.

## 12. Funciones

Una función es un bloque de código con nombre que puedes reutilizar. Se define con `def` y se **ejecuta al llamarla**.

```python
def saludar():
    print('Hola')

saludar()    # sin esta línea, la función nunca corre
saludar()    # puedes llamarla las veces que quieras
```

### Parámetros y argumentos

```python
def saludar(nombre):
    print(f'Hola, {nombre}')

saludar('Vale')    # Hola, Vale
saludar('Ana')

def sumar(a, b):
    print(a + b)

sumar(2, 3)        # 5
sumar(2)           # TypeError: falta un argumento
```

El **parámetro** es el nombre dentro de la definición (`nombre`); el **argumento** es el valor que pasas al llamarla (`'Vale'`).

### return: devolver un resultado

**Confusión muy común:** `print` muestra algo en pantalla; `return` **entrega un valor** para usarlo después.

```python
def sumar_print(a, b):
    print(a + b)

def sumar_return(a, b):
    return a + b

x = sumar_print(2, 3)     # imprime 5, pero x vale None
y = sumar_return(2, 3)    # no imprime; y vale 5
print(y * 10)             # 50
```

Detalles sobre `return`:

- Al ejecutarse un `return`, la función **termina**; lo que está debajo ya no corre.
- Una función sin `return` devuelve `None`.
- Puede devolver varios valores: `return minimo, maximo` (los recibes con `a, b = funcion()`).

```python
def es_par(n):
    return n % 2 == 0

print(es_par(4))    # True
print(es_par(7))    # False

def clasificar(nota):
    if nota >= 70:
        return 'Aprobado'
    return 'Reprobado'     # solo llega aquí si no entró al if
```

### Valores por defecto y argumentos por nombre

```python
def saludar(nombre, saludo='Hola'):
    return f'{saludo}, {nombre}'

print(saludar('Vale'))                 # Hola, Vale
print(saludar('Vale', 'Buenos días'))  # Buenos días, Vale
print(saludar(saludo='Hey', nombre='Ana'))   # por nombre, en cualquier orden
```

Los parámetros con valor por defecto van **al final** de la lista de parámetros.

### Variables locales y globales

Lo que creas dentro de una función **solo existe dentro de ella**.

```python
def calcular():
    resultado = 10
    return resultado

calcular()
print(resultado)    # NameError: resultado no existe aquí afuera
```

Si necesitas ese valor afuera, devuélvelo con `return` y guárdalo: `r = calcular()`.

### Funciones con ciclos y condiciones

```python
def contar_vocales(texto):
    total = 0
    for letra in texto.lower():
        if letra in 'aeiou':
            total += 1
    return total

print(contar_vocales('Programación'))    # 5

def buscar_primero_par(lista):
    for n in lista:
        if n % 2 == 0:
            return n        # sale de la función en cuanto lo encuentra
    return None             # solo si no encontró ninguno
```

Error típico: poner el `return` **dentro** del `for` en el lugar equivocado, y que la función termine en la primera vuelta.

### Buenas costumbres

- Que cada función haga **una** cosa.
- Nombres con verbos: `calcular_promedio`, `es_primo`, `contar_vocales`.
- Una función puede llamar a otra.
- Define la función **antes** de llamarla en tu archivo.
- Si quieres explicar qué hace, escribe un texto entre triples comillas en la primera línea de la función (docstring).

## 13. Cómo leer los errores y cómo practicar

Cuando Python falla, muestra un mensaje. **Lee la última línea primero**: dice el tipo de error y la línea donde ocurrió.

| Error | Qué significa | Causa típica |
| --- | --- | --- |
| `SyntaxError` | La escritura es inválida | Falta `:`, comilla o paréntesis sin cerrar, `=` en vez de `==` |
| `IndentationError` | Mala indentación | Mezclaste espacios, o falta sangría tras `:` |
| `NameError` | Nombre no definido | Typo en la variable, o la usaste antes de crearla |
| `TypeError` | Tipo equivocado | `'5' + 5`, o faltan argumentos a una función |
| `ValueError` | Valor inválido | `int('hola')` |
| `IndexError` | Posición inexistente | `lista[10]` en una lista corta |
| `ZeroDivisionError` | División entre cero | `x / 0` |

### Técnicas para destrabarte

1. **Escribe el plan en comentarios antes de programar:** qué datos entran, qué pasos hay y qué debe salir.
2. **Imprime valores intermedios** con `print()` para ver qué contiene cada variable en cada paso.
3. **Prueba con casos pequeños** que puedas resolver a mano, y compara con lo que da tu programa.
4. **Revisa los casos límite:** lista vacía, número cero, texto vacío, un solo elemento.
5. **Ejecuta un trozo a la vez** en lugar de escribir 50 líneas y probar al final.

### Práctica sugerida (en este orden)

- **Variables y texto:** pide nombre y apellido y muestra iniciales y la cantidad de letras; recorta un comentario a 13 caracteres y añade `...` si es más largo.
- **Operadores:** pide un número de 3 dígitos y muestra sus dígitos por separado usando `%` y `//`.
- **if/elif/else:** clasificar un triángulo según sus lados; calcular el precio con descuentos por tramos.
- **while:** menú que se repite hasta salir; adivinar un número con pistas.
- **for:** tabla de multiplicar; contar vocales; mayor y menor de una lista.
- **Listas:** eliminar duplicados de una lista; calcular el promedio de notas ingresadas.
- **Funciones:** convierte cada ejercicio anterior en una función con parámetros y `return`.

Cuando termines un ejercicio, mándamelo y lo revisamos juntas: te marco qué está bien, qué se puede simplificar y dónde se puede romper.
