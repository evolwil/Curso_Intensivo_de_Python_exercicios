'''
3.9 – Convidados para o jantar: Trabalhando com um dos programas dos
Exercícios de 3.4 a 3.7 (páginas 80 e 81), use len() para exibir uma mensagem
informando o número de pessoas que você está convidando para o jantar.
'''

convidados = ['Maira', 'Joana', 'Carla']
print("Cara " + convidados[0] + ", gostaria de convida-la para um jantar. Você aceita?")
print("Cara " + convidados[1] + ", gostaria de convida-la para um jantar. Você aceita?")
print("Cara " + convidados[2] + ", gostaria de convida-la para um jantar. Você aceita?")

print("\nCaras convidadas, foi encontrada uma mesa maior e por isso haverá mais pessoas para o jantar.\n")

#metódo insert permite inserir elemento em qualquer posição da lista, empurrando todo o restante para a direita
convidados.insert(0, 'Pedro')
convidados.insert(2, 'João')
#metódo append permite acrescentar elemento no final da lista
convidados.append('Cassia')

print(str(len(convidados)) + " pessoas foram convidadas para o jantar.")