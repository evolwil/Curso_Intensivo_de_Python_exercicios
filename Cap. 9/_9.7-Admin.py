'''
9.7 – Admin: Um administrador é um tipo especial de usuário. Escreva uma classe
chamada Admin que herde da classe User escrita no Exercício 9.3 (página 226),
ou no Exercício 9.5 (página 232). Adicione um atributo privileges que armazene
uma lista de strings como "can add post", "can delete post" "can ban user",
e assim por diante. Escreva um método chamado show_privileges() que liste o
conjunto de privilégios de um administrador. Crie uma instância de Admin e chame
seu método.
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


class Admin(User):
    """ Representando aspectos específicos de um Admin. """

    def __init__(self, first_name, last_name, location, field):
        """ Incializando os atributos da classe pai e adicionando novos atributos. """

        super().__init__(first_name, last_name, location, field)
        self.privileges = ['can add post', 'can delete post', 'can ban user']

    def show_privileges(self):
        """ Exibe os privilégios de um Admin. """
        print("Admin has the following privileges: ")
        for privilege in self.privileges:
            print("- " + privilege)


user = Admin('willian', 'franco', 'uberlânida', 'technology')
user.describe_user()
user.show_privileges()