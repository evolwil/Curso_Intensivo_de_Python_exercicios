# Função simples que aceita um primeiro nome e um sobrenome e devolve um nome completo formatado de modo elegante 
# que iremos testar

def get_formatted_name(first, last, middle=''):
    """ Gera um nome completo formatado de modo elegante. """
    if middle:
        full_name = first + ' ' + middle + ' ' + last
    else:
        full_name = first + ' ' + last
    return full_name.title()