'''
9.3 – Usuários: Crie uma classe chamada User. Crie dois atributos de nomes
first_name e last_name e, então, crie vários outros atributos normalmente
armazenados em um perfil de usuário. Escreva um método de nome
describe_user() que apresente um resumo das informações do usuário. Escreva
outro método chamado greet_user() que mostre uma saudação personalizada ao
usuário.
Crie várias instâncias que representem diferentes usuários e chame os dois
métodos para cada usuário.
'''

class User():
    """ Uma tentativa simples de representar um usuário """
    def __init__(self, first_name, last_name, location, field):
        self.first = first_name
        self.last = last_name
        self.location = location
        self.field = field


    def describe_user(self):
        """ Descreve as informações do usuário. """
        print("Full name: " + self.first.title() + " " + self.last.title())
        print("Location: " + self.location.title())
        print("Field: " + self.field.title())

    def greet_user(self):
        """ Mensagem de saudação ao usuário. """
        print("Hello, " + self.first.title() + " " + self.last.title() + ".\nWelcome!\n")


user_0 = User('willian', 'franco', 'uberlândia', 'technology')
user_1 = User('albert', 'einstein', 'princeton', 'physics')
user_2 = User('cecilia', 'franco', 'monte carmelo', 'aesthetic')

user_0.describe_user()
user_0.greet_user()

user_1.describe_user()
user_1.greet_user()

user_2.describe_user()
user_2.greet_user()