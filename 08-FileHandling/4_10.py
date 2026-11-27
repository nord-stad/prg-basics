import csv

file_name = 'clothing.csv'

print('PRODUCTS: PRICE < 60 AND STOCK < 40')
print('===================================')

with open(file_name, 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        price = float(row['Price'])
        stock = int(row['Stock_Quantity'])
        if price < 60 and stock < 40:
            print(row['Product_Name'] + ', price: ' + row['Price'] + ', stock: ' + row['Stock_Quantity'])