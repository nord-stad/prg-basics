import json
import urllib.request

url = 'https://api.nbp.pl/api/exchangerates/rates/c/eur/last/10/?format=json'
file_name = 'euro.json'

try:
    with urllib.request.urlopen(url, timeout=10) as response:
        data = json.load(response)
except Exception as error:
    print('Could not download data from NBP:', error)
else:
    with open(file_name, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
    print(f"Saved {len(data['rates'])} Euro rates to {file_name}")

with open('euro.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

print(f"{'Date':<16}{'Buying Rate':<16}Selling Rate")
print('=' * 44)
for rate in data['rates']:
    print(f"{rate['effectiveDate']:<16}{rate['bid']:<16.4f}{rate['ask']:.4f}")
