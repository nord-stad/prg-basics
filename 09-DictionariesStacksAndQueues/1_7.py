products = {
    'Laptop': 15,
    'Desktop PC': 10,
    'Monitor': 25,
    'Keyboard': 50,
    'Mouse': 60,
    'External Hard Drive': 30,
    'Printer': 12,
    'Router': 20,
    'USB Flash Drive': 100,
    'Graphics Card': 8
}

max_letter = 0
for key, value in products.items():
    if len(key) > max_letter:
        max_letter = len(key)

max_letter += 3

print(f"{'PRODUCT':<{max_letter}}QUANTITY")
total = 0
for product, quantity in products.items():
    print(f"{product:<{max_letter}}{quantity}")
    total += quantity

print('-' * 30)
print(f"{'TOTAL':<22}{total}")