# Passando uma lista para uma função

def greeter_users(names):
    """ Exibe uma saudações simples a usuários presentes na lista """
    for name in names:
        print("\nHello, " + name.title() + ".\nWelcome!")

users_names = ['Willian', 'Ana', 'Patricia']
greeter_users(users_names)