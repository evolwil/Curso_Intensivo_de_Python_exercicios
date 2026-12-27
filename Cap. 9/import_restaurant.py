'''
9.10 – Importando Restaurant: Usando sua classe Restaurant mais recente,
armazene-a em um módulo. Crie um arquivo separado que importe Restaurant.
Crie uma instância de Restaurant e chame um de seus métodos para mostrar que
a instrução import funciona de forma apropriada.
'''
""" Uma classe que pode ser usada para representar um restaurante. """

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
