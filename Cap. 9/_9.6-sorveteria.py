'''
9.6 – Sorveteria: Uma sorveteria é um tipo específico de restaurante. Escreva uma
classe chamada IceCreamStand que herde da classe Restaurant escrita no
Exercício 9.1 (página 225) ou no Exercício 9.4 (página 232). Qualquer versão da
classe funcionará; basta escolher aquela de que você mais gosta. Adicione um
atributo chamado flavors que armazene uma lista de sabores de sorvete. Escreva
um método para mostrar esses sabores. Crie uma instância de IceCreamStand e
chame esse método.
'''

class Restaurant():
    """ Uma tentativa simples de modelar um restaurante """

    def __init__(self, restaurant_name, cuisine_type):
        self.name = restaurant_name
        self.cuisine = cuisine_type

    def describe_restaurant(self):
        """ Simula um restaurante sendo descrito """
        print("Restaurant's name is " + self.name.title() + ".")
        print("Cuisine's type is " + self.cuisine.title() + ".")
        
    def open_restaurant(self):
        """ Simula um restaurante aberto. """
        print("The " + self.name.title() + " is open.")


class IceCreamStand(Restaurant):
    """ Representa apectos específicos de uma sorveteria. """

    def __init__(self, restaurant_name, cuisine_type):
        """ 
        Inicializa os atributos de classe-pai.
        Em seguida, inicializa os atributos específicos de uma sorveteria.
        """

        super().__init__(restaurant_name, cuisine_type)
        self.flavors = ['creme', 'ovomaltine', 'maracuja', 'morango']

    def get_flavor(self):
        """ Exibe os sabores de sorvetes disponíveis. """
        print("The flavors available are: ")
        for flavor in self.flavors:
            print("- " + flavor.title())

sorvetes = IceCreamStand('Fri bom', 'sorveteria')
sorvetes.describe_restaurant()
sorvetes.get_flavor()