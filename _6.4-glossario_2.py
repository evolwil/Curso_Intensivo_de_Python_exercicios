'''
6.4 – Glossário 2: Agora que você já sabe como percorrer um dicionário com um
laço, limpe o código do Exercício 6.3 (página 148), substituindo sua sequência de
instruções print por um laço que percorra as chaves e os valores do dicionário.
Quando tiver certeza de que seu laço funciona, acrescente mais cinco termos de
Python ao seu glossário. Ao executar seu programa novamente, essas palavras e
significados novos deverão ser automaticamente incluídos na saída.
'''

glossario = {
    'append': 'acrescenta item',
    'insert': 'inseri item',
    'upper': 'coloca em caixa alta',
    'lower': 'coloca em caixa baixa',
    'title': 'deixa a primeira letra em maíusculo',
    'items': 'cria uma lista com os pares chave-valor do dicionário',
    'key': 'cria uma lista somente com as chaves do dicionário',
    'value': 'cria uma lista somente com os valores do dicionário',
    'set': 'é um conjunto que cria uma lista de itens sem repetição',
    'sorted': 'organiza a lista de forma temporaria',
}

for key, value in glossario.items():
    print(key + " " + value)