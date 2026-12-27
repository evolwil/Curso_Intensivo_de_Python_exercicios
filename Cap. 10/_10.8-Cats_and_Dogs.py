'''
10.8 – Gatos e cachorros: Crie dois arquivos, cats.txt e dogs.txt. Armazene pelo
menos três nomes de gatos no primeiro arquivo e três nomes de cachorro no
segundo arquivo. Escreva um programa que tente ler esses arquivos e mostre o
conteúdo do arquivo na tela. Coloque seu código em um bloco try-except para
capturar o erro FileNotFound e apresente uma mensagem simpática caso o
arquivo não esteja presente. Mova um dos arquivos para um local diferente de seu
sistema e garanta que o código no bloco except seja executado de forma
apropriada.
'''

def file_reader(filename):
    """ Lê arquivos. """
    try:
        with open(filename) as f_obj:
            names = f_obj.read()
    except FileNotFoundError:
            msg = "\nThe file " + filename + " does not exist.\n"
            print(msg)
    else:
        print(names)

filenames = ['dogs.txt', 'cats.txt']
for filename in filenames:
    file_reader(filename)