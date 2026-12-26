'''
8.6 – Nomes de cidade: Escreva uma função chamada city_country() que
aceite o nome de uma cidade e seu país. A função deve devolver uma string
formatada assim:
"Santiago, Chile"
Chame sua função com pelo menos três pares cidade-país e apresente o valor
devolvido.
'''

def city_country(name, country):
    formatted = '"' + name.title() + ', ' + country.title() + '"'
    return formatted

city = city_country('monte carmelo', 'brasil')
print(city)

city = city_country('uberlândia', 'brasil')
print(city)


city = city_country('uberaba', 'brasil')
print(city)
