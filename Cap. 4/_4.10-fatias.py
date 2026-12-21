'''
4.10 – Fatias: Usando um dos programas que você escreveu neste capítulo,
acrescente várias linhas no final do programa que façam o seguinte:
• Exiba a mensagem Os três primeiros itens da lista são: Em seguida, use uma fatia
para exibir os três primeiros itens da lista desse programa.
• Exiba a mensagem Três itens do meio da lista são:. Use uma fatia para exibir três
itens do meio da lista.
• Exiba a mensagem Os três últimos itens da lista são:. Use uma fatia para exibir
os três últimos itens da lista.
'''

#cria uma lista com os valores ao cubo de 1 até 10
cubos = [value**3 for value in range(1, 11)]
for cubo in cubos:
    print(cubo)

print("Os três primeiros itens da lista são:")
print(cubos[0:3])

print("Três itens do meio são:")
print(cubos[3:6])

print("os três últimos itens da lista são:")
print(cubos[-3:])
