# O programa começa com duas listas uma de uncofirmed_users com três usuários não confirmados 
# ['Joao', 'Pedro', 'Alice'] e outra que inicia vazia de confirmed_users.
unconfirmed_users = ['Joao', 'pedro', 'Alice']
confirmed_users = []

# Laço para percorrer a lista de usuários não confirmados até ela se tornar vazia 
while unconfirmed_users:
    current_user = unconfirmed_users.pop() # linha que retira um usuário da lista unconfirmed_users com o método pop e adiciona na variável current_user
    confirmed_users.append(current_user) # linha que acrescenta o usuário a lista de usuários confirmados
    print("Verifying user: " + current_user.title())

print("The following users were confirmed: ")
for confirmed_user in confirmed_users:
    print("\t" + confirmed_user.title())