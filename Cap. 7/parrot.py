# Deixando o usuário decidir quando ele quer sair 
prompt = "\nLet me something and I'll reapet it back to you:"
prompt += "\nEnter 'quit' to end the program. "

active = True

while active:
    message = input(prompt)
    if message == 'quit':
        active = False
    else:
       print(message)