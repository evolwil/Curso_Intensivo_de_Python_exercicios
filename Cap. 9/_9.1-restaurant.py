'''
9.1 – Restaurante: Crie uma classe chamada Restaurant. O método __init__()
de Restaurant deve armazenar dois atributos: restaurant_name e cuisine_type.
Crie um método chamado describe_restaurant() que mostre essas duas
informações, e um método de nome open_restaurant() que exiba umamensagem informando que o restaurante está aberto.
Crie uma instância chamada restaurant a partir de sua classe. Mostre os dois
atributos individualmente e, em seguida, chame os dois métodos.
'''

from import_restaurant import Restaurant
restaurant = Restaurant('mineiro', 'brasileira')
print(restaurant.name.title() + " - " + restaurant.cuisine.title())
restaurant.describe_restaurant()
restaurant.open_restaurant()