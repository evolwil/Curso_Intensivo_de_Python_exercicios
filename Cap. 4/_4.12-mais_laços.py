'''
4.12 – Mais laços: Todas as versões de foods.py nesta seção evitaram usar laços
for para fazer exibições a fim de economizar espaço. Escolha uma versão de
foods.py e escreva dois laços for para exibir cada lista de comidas.
'''

my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]

my_foods.append('canolli')
friend_foods.append('ice cream')

print("My favorite foods are: ")
for food in my_foods:
    print(food.title())

print("\nMy friend's favorite food are: ")
for food in friend_foods:
    print(food.title())