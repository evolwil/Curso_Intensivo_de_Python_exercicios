'''
9.8 – Privilégios: Escreva uma classe Privileges separada. A classe deve ter um
atributo privileges que armazene uma lista de strings conforme descrita no
Exercício 9.7. Transfira o método show_privileges() para essa classe. Crie uma
instância de Privileges como um atributo da classe Admin. Crie uma nova
instância de Admin e use seu método para exibir os privilégios.
'''

import modulo_admin


user = modulo_admin.Admin('willian', 'franco', 'uberlânida', 'technology')
user.describe_user()
user.privileges.show_privileges()