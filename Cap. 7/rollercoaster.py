# Usando int() para aceitar entradas numéricas

altura = input("Quão alto você é, em centímetros? ")
altura = int(altura)

if altura >= 150:
    print("\nVocê é alto o bastante para andar na montanha russa!")
else:
    print("\nVocê vai ser capaz de andar na montanha russa quando for um pouco mais velho.")