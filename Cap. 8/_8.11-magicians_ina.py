'''
8.11 – Mágicos inalterados: Comece com o trabalho feito no Exercício 8.10.
Chame a função make_great() com uma cópia da lista de nomes de mágicos.
Como a lista original não será alterada, devolva a nova lista e armazene-a em uma
lista separada. Chame show_magicians() com cada lista para mostrar que você
tem uma lista de nomes originais e uma lista com a expressão o Grande
adicionada ao nome de cada mágico.
'''

def make_great(magicians):
    for count in range(len(magicians)):
        magicians[count] = 'big ' + magicians[count]
    return magicians

def show_magicians(magicians):
    for magician in magicians:
        print("\nHello, " + magician.title() + ".")

magicians = ['willian', 'pedro', 'joão', 'ana']
big = []
big = make_great(magicians[:])
show_magicians(big)
show_magicians(magicians) 