favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

for name, language in favorite_languages.items():
    print(name.title() + "'s favorite language is " + language.title() + ".")

print('\n')

#percorrendo todas as chaves de um dicionário com um laço
for name in favorite_languages.keys():
    print(name.title())

print('\n')

#percorrendo todos os valores de um dicionário com um laço
for language in set(favorite_languages.values()):
    print(language.title())

print('------- parte 2 -------')

favorite_languages = {
    'jen': ['python', 'ruby'],
    'sarah': ['c'],
    'edward': ['ruby', 'go'],
    'phil': ['python', 'haskell'],
}

for name, languages in favorite_languages.items():
    print(name.title() + "s favorite languages are: ")
    for language in languages:
        print("\t" + language.title())