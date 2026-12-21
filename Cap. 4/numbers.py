#trabalhando com lista de números

for value in range(1,6): 
    print(value)

#a função range() conta do primeiro valor até e para quando atinge o ultimo valor, mas não o ultiliza nem assume ele.
#a função list() cria uma lista e a função range() preenche essa lista.
numbers = list(range(1,6))
print(numbers)

#é possível ignorar alguns números com range()
even_numbers = list(range(2, 11, 2)) 
print(even_numbers)

squares = []
for value in range(1,11):
    squares.append(value**2)

print(squares)


#funções específicas para listas de números
digits = [1,2,3,4,5,6,7,8,9,0]
print(min(digits))
print(max(digits))
print(sum(digits))

#list comprehensions
squares = [value**2 for value in range(1,11)]
print(squares)
