'''
8.10 – Grandes mágicos: Comece com uma cópia de seu programa do Exercício
8.9. Escreva uma função chamada make_great() que modifique a lista de
mágicos acrescentando a expressão o Grande ao nome de cada mágico. Chame
show_magicians() para ver se a lista foi realmente modificada.
'''

def make_great(magicians):
    for count in range(len(magicians)):
        magicians[count] = 'big ' + magicians[count]

def show_magicians(magicians):
    for magician in magicians:
        print("\nHello, " + magician.title() + ".")

magicians = ['willian', 'pedro', 'joão', 'ana']
make_great(magicians)
show_magicians(magicians)    