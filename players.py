#para criar uma fatia é necessário especificar o índice com que quer trabalhar
players = ['charles', 'martina', 'michael', 'florence', 'eli']
#imprime os 3 primeiros players
print(players[0:3])

#imprime o segundo, terceiro e quarto player
print(players[1:4])

#imprime do inicio até a posição anterio do índice fornecido
print(players[:4])

#imprime do terceiro player até o último
print(players[2:])

#imprime os 3 últimos players
print(players[-3:])

#percorrendo uma fatia com umm laço
print("Here are the first three players on my team:")
for player in players[:3]:
    print(player.title())