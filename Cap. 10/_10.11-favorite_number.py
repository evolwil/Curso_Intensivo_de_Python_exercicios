'''
10.11 – Número favorito: Escreva um programa que pergunte qual é o número
favorito de um usuário. Use json.dump() para armazenar esse número em um
arquivo. Escreva um programa separado que leia esse valor e apresente a
mensagem “Eu sei qual é o seu número favorito! É _____.”.
'''

import json

filename = 'number_fav.json'

number = input("What's your favorite number?\n")
with open(filename, 'w') as f_obj:
    json.dump(number, f_obj)