with open('countries.txt', 'r', encoding='utf-8') as file:
    number = 1
    for line in file:
        print(str(number) + '. ' + line.strip())   # strip() removes the newline
        number += 1
