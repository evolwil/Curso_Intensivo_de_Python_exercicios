'''
10.5 – Enquete sobre programação: Escreva um laço while que pergunte às
pessoas por que elas gostam de programação. Sempre que alguém fornecer um
motivo, acrescente-o em um arquivo que armazene todas as respostas.
'''

while True:
    name = input("What's your name?\n(Enter 'q' to quit)\n")
    if name == 'q':
        break
    poll = input("Why do you like to programming?\n(Enter 'q' to quit)\n")
    if poll == 'q':
        break

    with open('poll.txt', 'a') as file_object:
        file_object.write(name.title() + " - " + poll + "\n")