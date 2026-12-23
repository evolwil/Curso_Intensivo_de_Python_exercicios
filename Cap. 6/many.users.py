# Um dicionário em um dicionário

users = {
    'aeinstein': {
        'first': 'albert',
        'last': 'einstein',
        'location': 'princeton',
    },

    'mcurie': {
        'first': 'maria',
        'last': 'curie',
        'location': 'paris',       
    }
}

for user, user_info in users.items():
    print("\nUsername: " + user)
    full_name = user_info['first'].title() + " " + user_info['last'].title()
    print("\tFull name: " + full_name)
    print("\tLocation: " + user_info['location'].title())