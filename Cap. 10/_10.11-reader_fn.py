# Leitor do número favorito do exercício 10.11

import json

filename = 'number_fav.json'

with open(filename) as f_obj:
    number = json.load(f_obj)

print("Eu sei qual é o seu número favorito! É " + number + ".")