import re

email_file = 'report.txt'

with open(email_file, 'r', encoding='utf-8') as file:
    email = file.read()

pattern = r'€\s?(\d+(?:\.\d+)?)'

amounts = re.findall(pattern, email)

total = 0
for amount in amounts:
    total += float(amount)

print('Amounts found:', amounts)
print('Total money spent: €' + format(total, '.2f'))