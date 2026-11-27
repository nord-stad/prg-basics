import re

username = input('Enter username: ')
password = input('Enter password: ')

username_pattern = r'^[a-z]{6,}$'
password_pattern = r'^[A-Za-z0-9_]{8,}$'

username_match = re.match(username_pattern, username)
password_match = re.match(password_pattern, password)

# print results
if username_match and password_match:
    print('Username and password are correct.')
else:
    if not username_match:
        print('Incorrect username: at least 6 characters, lowercase letters only.')
    if not password_match:
        print('Incorrect password: at least 8 characters, only letters, digits and _.')
