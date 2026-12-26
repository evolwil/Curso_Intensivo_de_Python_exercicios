'''
9.2 – Três restaurantes: Comece com a classe do Exercício 9.1. Crie três
instâncias diferentes da classe e chame describe_restaurant() para cada
instância.
'''

class Restaurant():
    """ Uma tentativa simples de modelar um restaurante """

    def __init__(self, restaurant_name, cuisine_type):
        self.name = restaurant_name
        self.cuisine = cuisine_type

    def describe_restaurant(self):
        """ Simula um restaurante sendo descrito """
        print("Restaurant's name is " + self.name.title() + ".")
        print("Cuisine's type is " + self.cuisine + ".\n")
        
    def open_restaurant(self):
        """ Simula um restaurante aberto. """
        print("The " + self.name.title() + " is open.")


restaurant_0 = Restaurant('mineiro', 'brasileira')
restaurant_1 = Restaurant('carioca', 'brasileira')
restaurant_2 = Restaurant('baiano', 'brasileira')

restaurant_0.describe_restaurant()
restaurant_1.describe_restaurant()
restaurant_2.describe_restaurant()
