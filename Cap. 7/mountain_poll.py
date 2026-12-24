# Preenchendo um dicionário com dados de entrada do usuário

responses = {}

# Define uma flag(bandeira) para indicar que a enquete está ativa
polling_active = True

while polling_active:
    # Pede o nome e a resposta da pessoa
    name = input("What is your name?\n")
    response = input("Which mountain would you like to climb someday?\n")

    # Armazena a resposta no dicionário
    responses[name] = response

    # Descobre se outra pessoa vai responder à enquete
    repeat = input("\nWould you like to let another person respond? (yes/no)\n")
    if repeat == 'no':
        polling_active = False


# A enquete foi concluída. Mostra os resultados
print("----Poll Results-----")
for name, response in  responses.items():
    print(name.title() + " would like to climb " + response.title() + ".\n")