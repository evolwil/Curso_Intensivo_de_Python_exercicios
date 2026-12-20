'''
3.10 – Todas as funções: Pensa em algo que você poderia armazenar em uma
lista. Por exemplo, você poderia criar uma lista de montanhas, rios, países,
cidades, idiomas ou qualquer outro item que quiser. Escreva um programa que crie
uma lista contendo esses itens e então utilize cada função apresentada neste
capítulo pelo menos uma vez.
'''

lista = ['Brasil']
print("\n" + str(lista))

#o método append() acrescenta no final da lista sem afetar qualquer outro elemento
lista.append('Argentina')
print("\n" + str(lista))

#o método insert() adiciona um novo elemento em qualquer posição da lista
lista.insert(1, 'Chile')
print("\n" + str(lista))

#a instrução del é usada para remover um item quando se conhece sua posição nela
del lista[2]
print("\n" + str(lista))

#o método pop() remove o último item de uma lista, mas permite que você trablhe com esse item depois da remoção (desde que você tenha salvado ele em uma variável)
popped_country = lista.pop()
print("\nPaís removido: " + popped_country)
print("" + str(lista))

#o método pop() também pode remover de qualquer posição desde que você conheça o indice
popped_country = lista.pop(0)
print("\nPaís removido: " + popped_country)
print("" + str(lista))

lista = ['Brasil']
print("\n" + str(lista))

#o método remove() é usado para remover item de acordo com seu valor
lista.remove("Brasil")
print("\n" + str(lista))

lista.append("Brasil")
lista.append("Chile")
lista.append("Argentina")
print("\n" + str(lista))

#a função sorted() permite exibir a lista de forma ordenada "termporariamente"
print("\n" + str(sorted(lista)))
print("\n" + str(lista))

#o método sort() altera a ordem da lista de forma permanente
lista.sort()
print("\n" + str(lista))
print("\n" + str(lista))

#o método reverse() inverte a ordem original de uma lista
lista.reverse()
print("\n" + str(lista))

#para voltar a forma original e só usar o método reverse novamente
lista.reverse()
print("\n" + str(lista))

#a função len() é usada para descobrir o tamaho de uma lista
print("\nA lista contém " + str(len(lista)) + " países.")

