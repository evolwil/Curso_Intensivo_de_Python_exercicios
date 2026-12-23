'''
6.5 – Rios: Crie um dicionário que contenha três rios importantes e o país que
cada rio corta. Um par chave-valor poderia ser 'nilo': 'egito'.
• Use um laço para exibir uma frase sobre cada rio, por exemplo, O Nilo corre
pelo Egito.
• Use um laço para exibir o nome de cada rio incluído no dicionário.
• Use um laço para exibir o nome de cada país incluído no dicionário.
'''

rios = {
    'nilo': 'egito',
    'amazonas': 'brasil',
    'danúbio': 'hungria',
}

for rio, pais in rios.items():
    print("O rio " + rio.title() + " corre pelo(a) " + pais.title() + ".\n")

print("\nOs rios que estão armazenados no dicionário são:")
for rio in set(rios.keys()):
    print(rio.title())

print("\nOs países que estão armazenados no dicionário são:")
for pais in sorted(set(rios.values())):
    print(pais.title())