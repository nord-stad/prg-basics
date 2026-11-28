import csv

def read_provinces(file_name):
    provinces = {}
    with open(file_name, 'r', encoding='utf-8', newline='') as file:
        reader = csv.reader(file)
        next(reader)                       # skip the header
        for row in reader:
            letter = row[0].strip()
            provinces[letter] = row[1].strip()
    return provinces


def count_vehicles(file_name, provinces):
    counts = {}
    for letter in provinces:
        counts[letter] = 0                 # every province starts with 0 cars
    unknown = 0

    with open(file_name, 'r', encoding='utf-8') as file:
        for line in file:
            number = line.strip().upper()
            if number == '':
                continue                   # skip empty lines
            letter = number[0]             # first letter = province
            if letter in counts:
                counts[letter] += 1
            else:
                unknown += 1
    return counts, unknown


provinces = read_provinces('province.csv')
counts, unknown = count_vehicles('vehicle.txt', provinces)

max_letter = 0
for key, value in provinces.items():
    if len(value) > max_letter:
        max_letter = len(value)

max_letter += 3

print(f"{'PROVINCE':<{max_letter}}CARS")
print('=' * 26)
total = 0
for letter, province in provinces.items():
    print(f"{province:<{max_letter}}{counts[letter]}")
    total += counts[letter]
print('-' * 26)
print(f"{'TOTAL':<{max_letter}}{total}")
if unknown > 0:
    print('Unknown registration numbers:', unknown)