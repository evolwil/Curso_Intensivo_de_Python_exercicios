'''
5.2 – Mais testes condicionais: Você não precisa limitar o número de testes que
criar em dez. Se quiser testar mais comparações, escreva outros testes e acrescente-
os em conditional_tests.py. Tenha pelo menos um resultado True e um False para
cada um dos casos a seguir:
• testes de igualdade e de não igualdade com strings;
• testes usando a função lower();
• testes numéricos que envolvam igualdade e não igualdade, maior e menor que,
maior ou igual a e menor ou igual a;
• testes usando as palavras reservadas and e or;
• testes para verificar se um item está em uma lista;
• testes para verificar se um item não está em uma lista.
'''

car = 'Ferrari'
print(car == 'Ferrari')
print(car == 'ferrari')


nome = 'Willian'
print(nome.lower() == 'willian')
print(nome.lower() == 'pedro')

age0 = 18
age1 = 24
print(age0 == 18)
print(age1 != 24)

print(age0 > 16)
print(age1 < 25)

print(age0 >= 18 and age1 <=24)
print(age0 <= 17 or age1 >= 25)

paises = ['Brasil', 'Chile', 'Argentina']
if 'Brasil' in paises:
    print('Brasil está na lista de países.\n')

if 'Portugal' not in paises:
    print("Portugal não está na lista de países.\n")
