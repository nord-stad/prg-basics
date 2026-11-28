import json

product = {}

product['name'] = input('Product name: ').strip()

while True:
    try:
        product['price'] = round(float(input('Price: ').replace(',', '.')), 2)
        break
    except ValueError:
        print('Please enter a number, e.g. 19.99')

while True:
    answer = input('Paid (yes/no): ').strip().lower()
    if answer in ['yes', 'y']:
        product['paid'] = True
        break
    if answer in ['no', 'n']:
        product['paid'] = False
        break
    print('Please answer yes or no.')

with open('product.json', 'w', encoding='utf-8') as file:
    json.dump(product, file, indent=4, ensure_ascii=False)

print('Product data has been saved to product.json')
