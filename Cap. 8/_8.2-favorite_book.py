'''
8.2 – Livro favorito: Escreva uma função chamada favorite_book() que aceite
um parâmetro title. A função deve exibir uma mensagem como Um dos meus
livros favoritos é Alice no país das maravilhas. Chame a função e não
se esqueça de incluir o título do livro como argumento na chamada da função.
'''

def favorite_book(title):
    print("One of the my favorite books is " + title.title() + ".\n")

favorite_book('harry potter')