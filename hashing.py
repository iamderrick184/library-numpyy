import hashlib

def hash_my_details():
    username=input('Enter username \n')
    password=input('Enter password \n')
    digest=hashlib.md5(password.encode()).hexdigest()
    return f'Welcome user {username} and with \n password{digest}'

print(hash_my_details())