'''
6.9 – Lugares favoritos: Crie um dicionário chamado favorite_places. Pense em
três nomes para usar como chaves do dicionário e armazene de um a três lugares
favoritos para cada pessoa. Para deixar este exercício um pouco mais interessante,
peça a alguns amigos que nomeiem alguns de seus lugares favoritos. Percorra o
dicionário com um laço e apresente o nome de cada pessoa e seus lugares
favoritos.
'''

favorite_places = {
    'willian': {
        'favorite_places': ['azul skatepark', 'cumpus educação física', 'pista mc']
    },

    'joao': {
        'favorite_places': ['quarto de casa', 'sorveteria', 'cinema']
    },

    'pedro': {
        'favorite_places': ['campus educação física', 'campinho']
    },
}

for nome, lugares in favorite_places.items():
    print("\nNome: " + nome.title())
    print("Lugares favoritos: "  + str(lugares['favorite_places']))
    