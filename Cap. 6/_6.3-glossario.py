'''
6.3 – Glossário: Um dicionário Python pode ser usado para modelar um dicionário
de verdade. No entanto, para evitar confusão, vamos chamá-lo de glossário.
• Pense em cinco palavras relacionadas à programação que você conheceu nos
capítulos anteriores. Use essas palavras como chaves em seu glossário e
armazene seus significados como valores.
• Mostre cada palavra e seu significado em uma saída formatada de modo
elegante. Você pode exibir a palavra seguida de dois-pontos e depois o seu
significado, ou apresentar a palavra em uma linha e então exibir seu significado
indentado em uma segunda linha. Utilize o caractere de quebra de linha (\n)
para inserir uma linha em branco entre cada par palavra-significado em sua
saída.
'''

glossario = {
    'append': 'acrescentar',
    'insert': 'inserir',
    'upper': 'caixa alta',
    'lower': 'caixa baixa',
    'title': 'primeira letra maíuscula',
}

print("append tem a função de " +
    glossario['append'] +
    " alguma informação no final da lista.\n")

print("insert tem a função de " +
    glossario['insert'] +
    " alguma informação em determinada posição conforme o indice fornecido.\n")

print("upper tem a função de colocar em " +
    glossario['upper'] +
    " todas as letras da palavra escolhida da lista.\n")

print("lower tem a função de colocar em " +
    glossario['lower'] +
    " todas as letras da palavra escolhida da lista.\n")

print("title tem a função de colocar a " +
    glossario['title'] +
    " no ínicio da palavra escolhida da lista.\n")