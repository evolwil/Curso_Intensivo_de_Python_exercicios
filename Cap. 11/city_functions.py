'''
11.1 – Cidade, país: Escreva uma função que aceite dois parâmetros: o nome de
uma cidade e o nome de um país. A função deve devolver uma única string no
formado Cidade, País, por exemplo, Santiago, Chile. Armazene a função em
um módulo chamado city_functions.py.
'''

def get_formatted_cities(city, country, population=''):
    """ Obtém o nome e país de uma cidade e delvove de forma formatada. """
    if population:
        formatted_cities = city + ', ' + country + ' - ' + population
    else:
        formatted_cities = city + ', ' + country
    return formatted_cities.title()