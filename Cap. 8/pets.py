# Argumentos posicionais
def describe_pet(animal_type, pet_name):
    """ Exibe informações sobre um animal de estimação """
    print("\nI have a " + animal_type + ".")
    print("My " + animal_type + "'s name is " + pet_name.title() + ".")

describe_pet('hamster', 'harry')
describe_pet('dog', 'willie')

# Chamando a função usando argumentos nomeados
describe_pet(animal_type='cat', pet_name='peludo')

# Reescrevendo a função usando valores default 
def describe_pet(pet_name, animal_type='dog'):
    """ Exibe informações sobre um animal de estimação """
    print("\nI have a " + animal_type + ".")
    print("My " + animal_type + "'s name is " + pet_name.title() + ".")

describe_pet('docinho')
describe_pet('belinha', 'cat')