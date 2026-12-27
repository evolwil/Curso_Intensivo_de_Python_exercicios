# Paths de arquivo
with open('Cap. 10/pi_digits.txt') as file_object:
    contents = file_object.read()
    print(contents)

# Lendo dados linha a linha
filename = '/home/willian/Documentos/GitHub/Curso_Intensivo_de_Python_exercicios/Cap. 10/pi_digits.txt'

with open(filename) as file_object:
    for line in file_object:
        print(line.rstrip())

# Criando uma lista de linhas de um arquivo
filename = '/home/willian/Documentos/GitHub/Curso_Intensivo_de_Python_exercicios/Cap. 10/pi_digits.txt'
with open(filename) as file_object:
    lines = file_object.readlines()

for line in lines:
    print(line.rstrip())

# Trabalhando com o conteúdo de um arquivo
filename = '/home/willian/Documentos/GitHub/Curso_Intensivo_de_Python_exercicios/Cap. 10/pi_digits.txt'
with open(filename) as file_object:
    lines = file_object.readlines()

pi_string = ''
for line in lines:
    pi_string += line.strip()

print(pi_string)
print(len(pi_string))