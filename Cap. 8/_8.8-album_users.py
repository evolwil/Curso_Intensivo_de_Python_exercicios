'''
8.8 – Álbuns dos usuários: Comece com o seu programa do Exercício 8.7.
Escreva um laço while que permita aos usuários fornecer o nome de um artista e o
título de um álbum. Depois que tiver essas informações, chame make_album() com
as entradas do usuário e apresente o dicionário criado. Lembre-se de incluir um
valor de saída no laço while.
'''

def make_album(name, title, flags=''):
    album = {'artist': name, 'title': title,}
    return album

while True:
    print("\nPlease tell me name and o title of the artist's album: ")
    print("(enter 'q' at any time to quit)")

    name = input("Artist's name: ")
    if name == 'q':
        break

    title = input("Title's album: ")
    if title == 'q':
        break

    album = make_album(name, title)
    print(album)
