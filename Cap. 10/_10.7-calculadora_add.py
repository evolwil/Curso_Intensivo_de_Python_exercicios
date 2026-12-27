'''
10.7 – Calculadora para adição: Coloque o código do Exercício 10.6 em um
laço while para que o usuário possa continuar fornecendo números, mesmo se
cometerem um erro e digitarem um texto no lugar de um número.
'''

print("Give me two numbers, and I'll add them.")
print("Enter 'q' to quit.")

while True:
    first_number = input("\nFirst number: ")
    if first_number == 'q':
        break
    second_number = input("Second number: ")
    if second_number == 'q':
        break
    try:
        answer = int(first_number) + int(second_number)
    except ValueError:
        print("You can't use a letter or a phrase!")
    else:
        print(answer)