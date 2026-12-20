'''
3.6 – Mais convidados: Você acabou de encontrar uma mesa de jantar maior,portanto agora tem mais espaço disponível. Pense em mais três convidados para o
jantar.
• Comece com seu programa do Exercício 3.4 ou do Exercício 3.5. Acrescente
uma instrução print no final de seu programa informando às pessoas que você
encontrou uma mesa de jantar maior.
• Utilize insert() para adicionar um novo convidado no início de sua lista.
• Utilize insert() para adicionar um novo convidado no meio de sua lista.
• Utilize append() para adicionar um novo convidado no final de sua lista.
• Exiba um novo conjunto de mensagens de convite, uma para cada pessoa que
está em sua lista.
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

