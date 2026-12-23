'''
6.6 – Enquete: Utilize o código em favorite_languages.py (página 150).
• Crie uma lista de pessoas que devam participar da enquete sobre linguagem
favorita. Inclua alguns nomes que já estejam no dicionário e outros que não
estão.
• Percorra a lista de pessoas que devem participar da enquete. Se elas já tiverem
respondido à enquete, mostre uma mensagem agradecendo-lhes por responder.
Se ainda não participaram da enquete, apresente uma mensagem convidando-as
a responder.
'''

favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

deve_participar = ['sarah', 'willian', 'mateus', 'pedro', 'jen']

print("The follwing languages have been mentioned:")
for language in set(favorite_languages.values()):
    print(language.title())

for nome in deve_participar:
    if nome in favorite_languages.keys():
        print("\nHi " + nome +
            ", thanks for answer our discovery!\n")
    else:
        print("\nHi " + nome.title() + ", you don't still answer our discovery. Would you like to answer?")