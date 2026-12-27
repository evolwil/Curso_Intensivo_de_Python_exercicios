'''
9.12 – Vários módulos: Armazene a classe User em um módulo e as classes
Privileges e Admin em um módulo separado. Em outro arquivo, crie uma instância
de Admin e chame show_privileges() para mostrar que tudo continua
funcionando de forma apropriada.
'''

""" Classe User que cria um usuário """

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
