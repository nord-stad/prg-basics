import json

with open('dogs.json', 'r', encoding='utf-8') as file:
    dogs = json.load(file)

print('DOGS YOUNGER THAN 5 YEARS')
print('=========================')
for dog in dogs:
    if dog['age'] < 5:
        for key, value in dog.items():
            print(key, ':', value)
        print()