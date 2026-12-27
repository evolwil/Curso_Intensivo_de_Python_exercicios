'''
10.4 – Lista de convidados: Escreva um laço while que pergunte o nome aos
usuários. Quando fornecerem seus nomes, apresente uma saudação na tela e
acrescente uma linha que registre a visita do usuário em um arquivo chamado
guest_book.txt. Certifique-se de que cada entrada esteja em uma nova linha do
arquivo.
'''
while True:
    name = input("\nWhat's your name?\n(Enter 'q' to quit.)\n")
    if name == 'q':
        break
    else:
        print("Hello, " + name.title() + ". Welcome!")

    with open('guest_book.txt', 'a') as file_object:
        file_object.write(name.title() + "\n")