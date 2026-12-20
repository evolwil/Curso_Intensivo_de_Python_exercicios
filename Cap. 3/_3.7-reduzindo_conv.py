'''
3.7 – Reduzindo a lista de convidados: Você acabou de descobrir que sua nova
mesa de jantar não chegará a tempo para o jantar e tem espaço para somente
dois convidados.
• Comece com seu programa do Exercício 3.6. Acrescente uma nova linha que
mostre uma mensagem informando que você pode convidar apenas duas pessoas
para o jantar.
• Utilize pop() para remover os convidados de sua lista, um de cada vez, até que
apenas dois nomes permaneçam em sua lista. Sempre que remover um nome de
sua lista, mostre uma mensagem a essa pessoa, permitindo que ela saiba que
você sente muito por não poder convidá-la para o jantar.
• Apresente uma mensagem para cada uma das duas pessoas que continuam na
lista, permitindo que elas saibam que ainda estão convidadas.
• Utilize del para remover os dois últimos nomes de sua lista, de modo que você
tenha uma lista vazia. Mostre sua lista para garantir que você realmente tem uma
lista vazia no final de seu programa.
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

print("Caro(a) " + convidados[0] + ", gostaria de convida-lo(a) para um jantar. Você aceita?")
print("Caro(a) " + convidados[1] + ", gostaria de convida-lo(a) para um jantar. Você aceita?")
print("Caro(a) " + convidados[2] + ", gostaria de convida-lo(a) para um jantar. Você aceita?")
print("Caro(a) " + convidados[3] + ", gostaria de convida-lo(a) para um jantar. Você aceita?")
print("Caro(a) " + convidados[4] + ", gostaria de convida-lo(a) para um jantar. Você aceita?")
print("Caro(a) " + convidados[-1] + ", gostaria de convida-lo(a) para um jantar. Você aceita?")


print("\nCaros convidados, venho lhes informar que a mesa não chegará a tempo. Terei que convidar somente duas pessos para o jantar\n")

ultimo_removido = convidados.pop(4)
print(ultimo_removido + ", sinto muito por não poder convida-lo(a) para o jantar. Remarcaremos em breve.")

ultimo_removido = convidados.pop(3)
print(ultimo_removido + ", sinto muito por não poder convida-lo(a) para o jantar. Remarcaremos em breve.")

ultimo_removido = convidados.pop(2)
print(ultimo_removido + ", sinto muito por não poder convida-lo(a) para o jantar. Remarcaremos em breve.")

ultimo_removido = convidados.pop(0)
print(ultimo_removido + ", sinto muito por não poder convida-lo(a) para o jantar. Remarcaremos em breve.")


print("\nCaro(a) " + convidados[0] + ", gostaria de convida-lo(a) para um jantar. Você aceita?")
print("Caro(a) " + convidados[1] + ", gostaria de convida-lo(a) para um jantar. Você aceita?\n")

del convidados[0]
del convidados[0]
print(convidados)
