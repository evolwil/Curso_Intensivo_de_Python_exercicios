'''
6.11 – Cidades: Crie um dicionário chamado cities. Use os nomes de três
cidades como chaves em seu dicionário. Crie um dicionário com informações sobre
cada cidade e inclua o país em que a cidade está localizada, a população
aproximada e um fato sobre essa cidade. As chaves do dicionário de cada cidade
devem ser algo como country, population e fact. Apresente o nome de cada
cidade e todas as informações que você armazenou sobre ela.
'''

cities = {
    'Uberlândia': {
        'country': 'brasil',
        'population': '700k',
        'fact': 'segunda maior cidade de minas gerais',
    },

    'Uberaba': {
        'country': 'brasil',
        'population': '300k',
        'fact': 'cidade em que Chico Xavier viveu',
    },

    'Monte Carmelo': {
        'country': 'brasil',
        'population': '50k',
        'fact': 'há um campus da UFU nessa cidade',
    }
}

for nomes, info in cities.items():
    print("\nCidade: " + nomes.title())
    print("País: " + info['country'].title())
    print("População: " + info['population'])
    print("Fato: " + info['fact'].title())