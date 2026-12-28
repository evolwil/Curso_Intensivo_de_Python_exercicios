'''
10.12 – Lembrando o número favorito: Combine os dois programas do Exercício
10.11 em um único arquivo. Se o número já estiver armazenado, informe o número
favorito ao usuário. Caso contrário, pergunte ao usuário qual é o seu número
favorito e armazene-o em um arquivo. Execute o programa duas vezes para
garantir que ele funciona.
'''
import json

filename = 'number_fav.json'

try:
    with open(filename) as f_obj:
        number = json.load(f_obj)
except FileNotFoundError:
    number = input("What's your favorite number?\n")
    with open(filename, 'w') as f_obj:
        json.dump(number, f_obj)
else:
    print("Eu sei qual é o seu número favorito! É " + number + ".")
