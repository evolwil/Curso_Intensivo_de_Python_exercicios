# Arquivos grande: um milhão de dígitos
# Programa para exibir as cinquenta primeiras casas decimais de pi de um arquivo com 1 milhão de casas decimais de pi

filename = 'Cap. 10/pi_million_digits.txt'

with open(filename) as file_object:
    lines = file_object.readlines()

pi_string = ''
for line in lines:
    pi_string += line.strip()

print(pi_string[:52] + '...')
print(len(pi_string))

# Seu aniversário está contido em pi?
birthday = input("Enter your birthday, in the form mmddyy: ")
if birthday in pi_string:
    print("Your birthday appers in the first million digits of pi!")
else:
    print("Your birthday does not appear in the first millions digits of pi.")