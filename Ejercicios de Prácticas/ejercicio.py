def mostrarnombre(nombres):
    for nombre in nombres:
        print(nombre.upper())
        if len(nombre) > 6:
            print('Este nombre tiene más de 6 letras')

listasnombres = ['Valeria', 'Alberto', 'Axel', 'Josue']
mostrarnombre(listasnombres)