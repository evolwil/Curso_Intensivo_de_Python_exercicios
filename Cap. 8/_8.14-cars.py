'''
8.16 – Importações: Usando um programa que você tenha escrito e que contenha
uma única função, armazene essa função em um arquivo separado. Importe a
função para o arquivo principal de seu programa e chame-a usando cada uma das
seguintes abordagens:
import nome_do_módulo
from nome_do_módulo import nome_da_função
from nome_do_módulo import nome_da_função as nfimport nome_do_módulo as nm
from nome_do_módulo import *
'''

import car_functions 
from car_functions import make_car
from car_functions import make_car as mk
import car_functions as cf
from car_functions import *

car = car_functions.make_car('subaru', 'outback', color='blue', tow_package=True)
car = make_car('subaru', 'outback', color='blue', tow_package=True)
car = mk('subaru', 'outback', color='blue', tow_package=True)
car = cf.make_car('subaru', 'outback', color='blue', tow_package=True)
car = make_car('subaru', 'outback', color='blue', tow_package=True)

print(car)