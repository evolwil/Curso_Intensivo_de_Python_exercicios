'''
7.8 – Lanchonete: Crie uma lista chamada sandwich_orders e a preencha com os
nomes de vários sanduíches. Em seguida, crie uma lista vazia chamada
finished_sandwiches. Percorra a lista de pedidos de sanduíches com um laço e
mostre uma mensagem para cada pedido, por exemplo, Preparei seu sanduíche
de atum. À medida que cada sanduíche for preparado, transfira-o para a lista de
sanduíches prontos. Depois que todos os sanduíches estiverem prontos, mostre uma
mensagem que liste cada sanduíche preparado.
'''

sandwich_orders = ['x-bacon', 'x-salada', 'x-tudo']

finished_sandwiches = []

while sandwich_orders:
    sandwich_order = sandwich_orders.pop()
    print("I prepared your sandwiche of " + sandwich_order)
    finished_sandwiches.append(sandwich_order)

print("\nI prepared the following sandwiches today:")
for sandwiches in finished_sandwiches:
    print("\t" + sandwiches)