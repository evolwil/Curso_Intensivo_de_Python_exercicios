'''
7.9 – Sem pastrami: Usando a lista sandwich_orders do Exercício 7.8, garanta
que o sanduíche de 'pastrami' apareça na lista pelo menos três vezes.
Acrescente um código próximo ao início de seu programa para exibir uma
mensagem informando que a lanchonete está sem pastrami e, então, use um laço
while para remover todas as ocorrências de 'pastrami' e sandwich_orders.
Garanta que nenhum sanduíche de pastrami acabe em finished_sandwiches.
'''

sandwich_orders = ['x-bacon', 'pastrami', 'x-salada', 'pastrami', 'x-tudo', 'pastrami']
print("\nList of sandwiches orders:")
for sandwiche in sandwich_orders:
    print("\t" + sandwiche)

print("\nToday, we don't have the toppings to prepare pastrami's sandwiche.")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

print("\nCurrent list of sandwiches orders actually:")
for sandwiche in sandwich_orders:
    print("\t" + sandwiche)