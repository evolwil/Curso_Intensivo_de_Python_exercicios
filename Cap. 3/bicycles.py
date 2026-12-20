bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[0].title())

message = "My first bibcycle was a " + bicycles[0].title() + "."
print(message)

bicycles.append('high one')
print(bicycles)

#o método sort() ordena uma lista de forma permanente
bicycles.sort()
print(bicycles)

#reverse=True faz com que a lista fique em ordem inversa
bicycles.sort(reverse=True)
print(bicycles)

bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print("\nHere is the original list:")
print(bicycles)

#a função sorted() ordena uma lista temporariamente
print("\nHere is the sorted list:")
print(sorted(bicycles))

print("\nHere is the original list again:")
print(bicycles)

#o método reverse() eixa a lista de forma inversa permanentemente, para voltar ao estado original basta usar o método novamente
bicycles.reverse()
print("\nOrdem inversa da lista: " + str(bicycles))

#a função len() é usada para descobrir o tamanho da lista
print("\nA lista tem " + str(len(bicycles)) + " itens.")
