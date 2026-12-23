''''
6.10 – Números favoritos: Modifique o seu programa do Exercício 6.2 (página
147) para que cada pessoa possa ter mais de um número favorito. Em seguida,
apresente o nome de cada pessoa, juntamente com seus números favoritos.
'''

favorite_numbers = {
    'joao': [1, 2, 3],
    'pedro': [5, 6, 7],
    'marcos': [8, 9],
    'joaquim': [11, 12, 13, 14],
    'guilherme': [13 ],
}

for nome in favorite_numbers:
    print("\nNome: " + str(nome.title()))
    print("Números favoritos: ")
    for lista in favorite_numbers[nome]:
        print("\t" + str(lista))