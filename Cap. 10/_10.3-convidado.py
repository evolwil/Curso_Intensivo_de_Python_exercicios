'''
10.3 – Convidado: Escreva um programa que pergunte o nome ao usuário.
Quando ele responder, escreva o nome em um arquivo chamado guest.txt.
'''

name = input("What's your name?\n")

with open('guest.txt', 'a') as file_object:
    file_object.write(name.title() + "\n")