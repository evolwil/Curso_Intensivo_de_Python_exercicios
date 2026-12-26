'''
8.15 – Impressão de modelos: Coloque as funções do exemplo print_models.py
em um arquivo separado de nome printing_functions.py. Escreva uma instrução
import no início de print_models.py e modifique o arquivo para usar as funções
importadas.
'''
def print_models(unprinted_desings, completed_models):
    """
    Simula a impressão de cada desing, até que não haja mais nenhum. 
    Transfere cada desing para completed_models após a impressão
    """
    while unprinted_desings:
        current_desing = unprinted_desings.pop()

        # Simula a criação de uma impressõa 3D a partir do desing
        print("Printing model: " + current_desing)
        completed_models.append(current_desing)


def show_completed_models(completed_models):
    """ Mostra todos os modelos impressos."""
    print("\nThe following models have been printed:")
    for completed_model in completed_models:
        print(completed_model)