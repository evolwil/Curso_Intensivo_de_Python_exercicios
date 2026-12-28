'''
11.3 – Funcionário: Escreva uma classe chamada Employee. O método
__init__() deve aceitar um primeiro nome, um sobrenome e um salário anual, e
deve armazenar cada uma dessas informações como atributos. Escreva um método
de nome give_raise() que some cinco mil dólares ao salário anual, por default,
mas que também aceite um valor diferente de aumento.
Escreva um caso de teste para Employee. Crie dois métodos de teste,
test_give_default_raise() e test_give_custom_raise(). Use o método
setUp() para que não seja necessário criar uma nova instância de funcionário em
cada método de teste. Execute seu caso de teste e certifique-se de que os dois
testes passem.
'''

import unittest
from employee import Employee

class TestEmployee(unittest.TestCase):
    """ Testes para 'employee.py'. """

    def setUp(self):
        # Método que incializa uma clase para ser usada durante todo o teste
        self.new_employee = Employee('willian', 'franco', 1300)

    def test_give_default_raise(self):
        """ Testa o aumento padrão para o funcionário. """
        self.new_employee.give_raise()
        self.assertEqual(self.new_employee.salary, 6300)

    def test_give_custom_raise(self):
        """ Testa o aumento customizado para o funcionário. """
        self.new_employee.give_raise(10000)
        self.assertEqual(self.new_employee.salary, 11300)

unittest.main()