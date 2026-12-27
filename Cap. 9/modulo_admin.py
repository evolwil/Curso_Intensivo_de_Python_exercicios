'''
9.11 – Importando Admin: Comece com seu programa do Exercício 9.8 (página
241). Armazene as classes User, Privileges e Admin em um módulo. Crie um
arquivo separado e uma instância de Admin e chame show_privileges() para
mostrar que tudo está funcionando de forma apropriada.
'''

""" Classes do exercício 9.8 """

from modulo_user import User

class Privileges():
    """ Representa os privilégios de um admin. """

    def __init__(self, privileges = ['can add post', 'can delete post', 'can ban user']):
        """ Cria um atributo que armazena uma lista de permissões que o admin tem. """
        self.privileges_admin = privileges
        
    def show_privileges(self):
        """ Exibe os privilégios de um Admin. """
        print("Admin has the following privileges: ")
        for privilege in self.privileges_admin:
            print("- " + privilege)


class Admin(User):
    """ Representando aspectos específicos de um Admin. """

    def __init__(self, first_name, last_name, location, field):
        """ Incializando os atributos da classe pai e adicionando novos atributos. """

        super().__init__(first_name, last_name, location, field)
        self.privileges = Privileges()