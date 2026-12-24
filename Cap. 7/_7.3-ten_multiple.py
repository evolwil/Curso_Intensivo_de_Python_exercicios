'''
7.3 – Múltiplos de dez: Peça um número ao usuário e, em seguida, informe se o
número é múltiplo de dez ou não.
'''

number = input("Enter a number and I'll tell if it is or isn't ten's multiple: ")
number = int(number)

if number % 10 == 0:
    print("\nThe number " + str(number) + " is ten's multiple.\n")
else:
    print("\nThe number " + str(number) + " isn't ten's multiple.\n")