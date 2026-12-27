'''
9.14 – Dados: O módulo random contém funções que geram números aleatórios
de várias maneiras. A função randint() devolve um inteiro no intervalo
especificado por você. O código a seguir devolve um número entre 1 e 6:
from random import randint
x = randint(1, 6)
Crie uma classe Die com um atributo chamado sides, cujo valor default é 6.
Escreva um método chamado roll_die() que exiba um número aleatório entre 1 eo número de lados do dado. Crie um dado de seis dados e lance-o dez vezes.
Crie um dado de dez lados e outro de vinte lados. Lance cada dado dez vezes
'''

from random import randint

class Die():
    """ Simula um dado. """
    
    def __init__(self, sides=6):
        self.sides = sides

    def roll_die(self):
        """ Simula o lançamento de um dado. """
        print(randint(1, self.sides))

die6 = Die()

count = 0
while count < 10:
    die6.roll_die()
    count += 1

print("\n---\n")

die10 = Die(10)

count = 0
while count < 10:
    die10.roll_die()
    count += 1

print("\n---\n")

die20 = Die(20)

count = 0
while count < 10:
    die20.roll_die()
    count += 1

print("\n---\n")

die60 = Die(60)

count = 0
while count < 6:
    die60.roll_die()
    count += 1