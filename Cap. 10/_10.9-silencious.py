'''
10.9 – Gatos e cachorros silenciosos: Modifique o seu bloco except do Exercício
10.8 para falhar silenciosamente caso um dos arquivos esteja ausente.
'''

def file_reader(filename):
    """ Lê arquivos. """
    try:
        with open(filename) as f_obj:
            names = f_obj.read()
    except FileNotFoundError:
        pass
    else:
        print(names)

filenames = ['dogs.txt', 'cats.txt']
for filename in filenames:
    file_reader(filename)