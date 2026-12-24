'''
7.2 – Lugares em um restaurante: Escreva um programa que pergunte ao usuário
quantas pessoas estão em seu grupo para jantar. Se a resposta for maior que oito,
exiba uma mensagem dizendo que eles deverão esperar uma mesa. Caso
contrário, informe que sua mesa está pronta.
'''

number_of_people = input("How many people are in your group? ")
number_of_people = int(number_of_people)

if number_of_people > 8:
    print("You'll have to wait for a table.\n")
else:
    print("Your table is ready.\nWelcome!\n")