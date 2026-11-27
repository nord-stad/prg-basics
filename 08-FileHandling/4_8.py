import re

pattern = r'\.\w{4}$'

with open('files.txt', 'r', encoding='utf-8') as file:
    for line in file:
        file_name = line.strip()
        if re.search(pattern, file_name):
            print(file_name)