'''
6.7 – Pessoas: Comece com o programa que você escreveu no Exercício 6.1
(página 147). Crie dois novos dicionários que representem pessoas diferentes e
armazene os três dicionários em uma lista chamada people. Percorra sua lista de
pessoas com um laço. À medida que percorrer a lista, apresente tudo que você
sabe sobre cada pessoa.
'''

person1 = {
    'first_name': 'willian',
    'last_name': 'franco',
    'age': '23',
    'city': 'uberlândia',
}

person2 = {
    'first_name': 'mateus',
    'last_name': 'palmieri',
    'age': '22',
    'city': 'uberlândia',
}

person3 = {
    'first_name': 'pedro',
    'last_name': 'silva',
    'age': '21',
    'city': 'monte carmelo',
}

people = [person1, person2, person3]

for person in people:
    print(person)