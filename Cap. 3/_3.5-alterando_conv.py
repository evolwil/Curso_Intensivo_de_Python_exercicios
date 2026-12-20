'''
3.5 – Alterando a lista de convidados: Você acabou de saber que um de seus
convidados não poderá comparecer ao jantar, portanto será necessário enviar um
novo conjunto de convites. Você deverá pensar em outra pessoa para convidar.
• Comece com seu programa do Exercício 3.4. Acrescente uma instrução print
no final de seu programa, especificando o nome do convidado que não poderá
comparecer.
• Modifique sua lista, substituindo o nome do convidado que não poderá
comparecer pelo nome da nova pessoa que você está convidando.
• Exiba um segundo conjunto de mensagens com o convite, uma para cada
pessoa que continua presente em sua lista.
'''

convidados = ['Maira', 'Joana', 'Carla']
print("Cara " + convidados[0] + ", gostaria de convida-la para um jantar. Você aceita?")
print("Cara " + convidados[1] + ", gostaria de convida-la para um jantar. Você aceita?")
print("Cara " + convidados[2] + ", gostaria de convida-la para um jantar. Você aceita?")

print("\nA Joana não poderá comparecer ao jantar.\n")

convidados[1] = 'Andreia'
print("Cara " + convidados[0] + ", gostaria de convida-la para um jantar. Você aceita?")
print("Cara " + convidados[1] + ", gostaria de convida-la para um jantar. Você aceita?")
print("Cara " + convidados[2] + ", gostaria de convida-la para um jantar. Você aceita?")


