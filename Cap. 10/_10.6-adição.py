'''
10.6 – Adição: Um problema comum quando pedir entradas numéricas ocorre
quando as pessoas fornecem texto no lugar de números. Ao tentar converter a
entrada para um int, você obterá um ValueError. Escreva um programa que peça
dois números ao usuário. Some-os e mostre o resultado. Capture o TypeError caso
algum dos valores de entrada não seja um número e apresente uma mensagem de
erro simpática. Teste seu programa fornecendo dois números e, em seguida, digite
um texto no lugar de um número.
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