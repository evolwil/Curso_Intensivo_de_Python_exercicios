""" Instâncias da classe OrderedDict se comportam quase do mesmo modo que os dicionários, execto que mantêm o controle da ordem em que os pares chave-valor são adicionados. """

from collections import OrderedDict

favorite_languages = OrderedDict()

favorite_languages['jen'] = 'python'
favorite_languages['sarah'] = 'c'
favorite_languages['edward'] = 'ruby'
favorite_languages['phill'] = 'python'

for name, language in favorite_languages.items():
    print(name.title() + "'s favorite language is " + language.title() + ".")