#"Python refere-se a valores que não podem mudar como imutáveis, e uma lista imutável é chamada de tupla."

dimensions = (200, 50)
print("Original dimensions:")
for dimension in dimensions:
    print(dimension)

dimensions = (400, 100)
print("\nModified dimensions:")
for dimension in dimensions:
    print(dimension)

#As tuplas são usadas quando se quer "armazenar um conjunto de valores que não deva ser alterado durante a vida de um programa."