file_name = 'it_company.csv'
lines_per_page = 5

with open(file_name, 'r', encoding='utf-8') as file:
    lines = file.read().splitlines()

i = 0
while i < len(lines):
    print(lines[i])
    i += 1
    if i % lines_per_page == 0 and i < len(lines):
        input('Press Enter key...')