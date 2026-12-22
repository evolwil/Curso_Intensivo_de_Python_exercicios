'''
6.2 – Números favoritos: Use um dicionário para armazenar os números favoritos
de algumas pessoas. Pense em cinco nomes e use-os como chaves em seu
dicionário. Pense em um número favorito para cada pessoa e armazene cada um
como um valor em seu dicionário. Exiba o nome de cada pessoa e seu número
favorito. Para que seja mais divertido ainda, faça uma enquete com alguns amigos
e obtenha alguns dados reais para o seu programa.
'''

favorite_numbers = {
    'joao': 2,
    'pedro': 5,
    'marcos': 8,
    'joaquim': 11, 
    'guilherme': 13,
}

print("Joao's favorite number is " +
    str(favorite_numbers['joao']) +
    ".\n")

print("Pedro's favorite number is " +
    str(favorite_numbers['pedro']) +
    ".\n")

print("Marcos's favorite number is " +
    str(favorite_numbers['marcos']) +
    ".\n")

print("Joaquim's favorite number is " +
    str(favorite_numbers['joaquim']) +
    ".\n")

print("Guilherme's favorite number is " +
    str(favorite_numbers['guilherme']) +
    ".\n")