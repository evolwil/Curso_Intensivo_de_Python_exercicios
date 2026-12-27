# Trabalhando com vários arquivos

def count_words(filename):
    """ Conta o número aproximado de palavras do arquivo. """
    try:
        with open(filename) as f_obj:
            contents = f_obj.read()
    except FileNotFoundError:
        msg = "Sorry, the file " + filename + " does not exist."
        print(msg)
    else:
        # Conta o número aproximado de palavras no arquivo
        words = contents.split()
        num_words = len(words)
        print("The file " + filename + " has about " + str(num_words) + " words.")

filenames = ['Cap. 10/alice.txt', 'Cap. 10/siddhartha.txt', 'Cap. 10/moby_dick.txt', 'Cap. 10/little_women.txt']
for filename in filenames:
    count_words(filename)