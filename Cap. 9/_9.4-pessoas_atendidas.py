'''
9.4 – Pessoas atendidas: Comece com seu programa do Exercício 9.1 (página
225). Acrescente um atributo chamado number_served cujo valor default é 0. Crie
uma instância chamada restaurant a partir dessa classe. Apresente o número de
clientes atendidos pelo restaurante e, em seguida, mude esse valor e exiba-o
novamente.
Adicione um método chamado set_number_served() que permita definir o
número de clientes atendidos. Chame esse método com um novo número e mostre o
valor novamente.
Acrescente um método chamado increment_number_served() que permita
incrementar o número de clientes servidos. Chame esse método com qualquer
número que você quiser e que represente quantos clientes foram atendidos, por
exemplo, em um dia de funcionamento.
'''

class Restaurant():
    """ Uma tentativa simples de modelar um restaurante """

    def __init__(self, restaurant_name, cuisine_type):
        self.name = restaurant_name
        self.cuisine = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        """ Simula um restaurante sendo descrito """
        print("Restaurant's name is " + self.name.title() + ".")
        print("Cuisine's type is " + self.cuisine)
        
    def open_restaurant(self):
        """ Simula um restaurante aberto. """
        print("The " + self.name.title() + " is open.")

    def read_number_served(self):
        """ Exibe o número de clientes atendidos no restaurante. """
        print("It was served " + str(self.number_served) + " clients until at moment")

    def set_number_served(self, clients):
        """ Permite definir o numero de clientes atendidos. """
        if clients >= 0:
            self.number_served = clients
        else:
            print("You can't add this client's number.")

    def increment_number_served(self, client):
        """ Modifica o número de clientes atendidos. """
        self.number_served += client



restaurant = Restaurant('mineiro', 'brasileira')
print(restaurant.name.title() + " - " + restaurant.cuisine.title())
restaurant.describe_restaurant()
restaurant.open_restaurant()
restaurant.number_served = 6
restaurant.read_number_served()
restaurant.set_number_served(7)
restaurant.read_number_served()
restaurant.increment_number_served(2)
restaurant.read_number_served()