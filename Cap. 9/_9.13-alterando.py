'''
9.13 – Reescrevendo o programa com OrderedDict: Comece com o Exercício
6.4 (página 155), em que usamos um dicionário-padrão para representar um
glossário. Reescreva o programa usando a classe OrderedDict e certifique-se de
que a ordem da saída coincida com a ordem em que os pares chave-valor foram
adicionados ao dicionário.
'''
from collections import OrderedDict


glossario = OrderedDict()

glossario['append'] = 'acrescenta item'
glossario['insert'] = 'inseri item'
glossario['upper'] = 'coloca em caixa alta'
glossario['lower'] = 'coloca em caixa baixa'
glossario['title'] = 'deixa a primeira letra em maíusculo'
glossario['items'] = 'cria uma lista com os pares chave-valor do dicionário'
glossario['key'] = 'cria uma lista somente com as chaves do dicionário'
glossario['value'] = 'cria uma lista somente com os valores do dicionário'
glossario['set'] = 'é um conjunto que cria uma lista de itens sem repetição'
glossario['sorted'] = 'organiza a lista de forma temporaria'


for key, value in glossario.items():
    print(key + " " + value)