file_name = 'powers.txt'

with open(file_name, 'w', encoding='utf-8') as file:
    for n in range(1, 101):
        line = str(n) + ',' + str(n ** 2) + ',' + str(n ** 3)
        print(line)
        file.write(line + '\n')

print('Results saved to', file_name)