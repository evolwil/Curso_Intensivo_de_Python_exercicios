'''
9.1 – Restaurante: Crie uma classe chamada Restaurant. O método __init__()
de Restaurant deve armazenar dois atributos: restaurant_name e cuisine_type.
Crie um método chamado describe_restaurant() que mostre essas duas
informações, e um método de nome open_restaurant() que exiba umamensagem informando que o restaurante está aberto.
Crie uma instância chamada restaurant a partir de sua classe. Mostre os dois
atributos individualmente e, em seguida, chame os dois métodos.
'''

class Restaurant():
    """ Uma tentativa simples de modelar um restaurante """

    def __init__(self, restaurant_name, cuisine_type):
        self.name = restaurant_name
        self.cuisine = cuisine_type

    def describe_restaurant(self):
        """ Simula um restaurante sendo descrito """
        print("Restaurant's name is " + self.name.title() + ".")
        print("Cuisine's type is " + self.cuisine)
        
    def open_restaurant(self):
        """ Simula um restaurante aberto. """
        print("The " + self.name.title() + " is open.")



restaurant = Restaurant('mineiro', 'brasileira')
print(restaurant.name.title() + " - " + restaurant.cuisine.title())
restaurant.describe_restaurant()
restaurant.open_restaurant()