'''
9.5 – Tentativas de login: Acrescente um atributo chamado login_attempts à sua
classe User do Exercício 9.3 (página 226). Escreva um método chamado
increment_login_attempts() que incremente o valor de login_attempts em 1.
Escreva outro método chamado reset_login_attempts() que reinicie o valor de
login_attempts com 0.
Crie uma instância da classe User e chame increment_login_attempts()várias vezes. Exiba o valor de login_attempts para garantir que ele foi
incrementado de forma apropriada e, em seguida, chame reset_login_attempts(). Exiba login_attempts novamente para garantir que
seu valor foi reiniciado com 0.
'''

class User():
    """ Uma tentativa simples de representar um usuário """
    def __init__(self, first_name, last_name, location, field):
        self.first = first_name
        self.last = last_name
        self.location = location
        self.field = field
        self.loging_attempts = 0

    def describe_user(self):
        """ Descreve as informações do usuário. """
        print("Full name: " + self.first.title() + " " + self.last.title())
        print("Location: " + self.location.title())
        print("Field: " + self.field.title())

    def greet_user(self):
        """ Mensagem de saudação ao usuário. """
        print("Hello, " + self.first.title() + " " + self.last.title() + ".\nWelcome!\n")

    def increment_login_attempts(self):
        """ Incrementa as tentativas de login em 1. """
        self.loging_attempts += 1

    def reset_login_attempts(self):
        """ Reinicia o valor de login_attempts com 0. """
        self.loging_attempts = 0

    def imprime_login_attempts(self):
        print("Login attempts: " + str(user_0.loging_attempts))

user_0 = User('willian', 'franco', 'uberlândia', 'technology')
user_0.increment_login_attempts()
user_0.increment_login_attempts()
user_0.increment_login_attempts()
user_0.describe_user()
user_0.imprime_login_attempts()
user_0.reset_login_attempts()
user_0.imprime_login_attempts()
