'''
7.4 – Ingredientes para uma pizza: Escreva um laço que peça ao usuário para
fornecer uma série de ingredientes para uma pizza até que o valor 'quit' seja
fornecido. À medida que cada ingrediente é especificado, apresente uma
mensagem informando que você acrescentará esse ingrediente à pizza.
'''

prompt = "Enter a toppings to your pizza:"
prompt += ("\n(Enter 'quit' to end your order.)\n")

active = True

while active:
    message = input(prompt)
    if message == 'quit':
        active = False
    else:
        print(message.title() + " was add on your pizza!\n")