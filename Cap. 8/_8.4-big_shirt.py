'''
8.4 – Camisetas grandes: Modifique a função make_shirt() de modo que as
camisetas sejam grandes por default, com uma mensagem Eu amo Python. Crie
uma camiseta grande e outra média com a mensagem default, e uma camiseta de
qualquer tamanho com uma mensagem diferente.
'''

def make_shirt(size='g', text='I love Python'):
    print("\nSize: " + size.upper())
    print("Text: " + text.upper())

make_shirt()
make_shirt('m')
make_shirt('p', 'l7nnon')
