# Operador de módulo divide um número por outro e devolve o resto
number = input("\nEnter a number and I'll tell if it's even or odd: ")
number = int(number)

if number % 2 == 0:
    print("\nThe number " + str(number) + " is even.")
else:
    print("\nThe number " + str(number) + " is odd.")