'''
7.10 – Férias dos sonhos: Escreva um programa que faça uma enquete sobre as
férias dos sonhos dos usuários. Escreva um prompt semelhante a este: Se pudesse
visitar um lugar do mundo, para onde você iria? Inclua um bloco de código que
apresente os resultados da enquete.
'''

responses = {}

poll_active = True

while poll_active:
    name = input("\nWhat is your name: ")
    response = input("\nIf could you to visit someplace in the world, where would you go? ")
    responses[name] = response

    repeat = input("\nWould you like to let another person respond? (yes/no)\n")
    if repeat == 'no':
        poll_active = False

print("----- Poll Results -----")
for name, response in responses.items():
    print(name.title() + " would like to visit " + response + ".\n")