price_list = {
    'T-shirt': 19.99,
    'Jeans': 49.99,
    'Jacket': 89.99,
    'Sneakers': 59.99,
    'Hat': 15.99
}

DISCOUNT = 0.10

max_letter = 0
for key, value in price_list.items():
    if len(key) > max_letter:
        max_letter = len(key)

max_letter += 3


def print_price_list(title, prices):
    print(title)
    print('=' * len(title))
    total = 0
    for product, price in prices.items():
        print(f"{product:<{max_letter}}{price:>8.2f}")
        total += price
    print('-' * 20)
    print(f"{'TOTAL':<{max_letter}}{total:>8.2f}")
    print()
    return total

print_price_list('PRICES BEFORE DISCOUNT', price_list)

for product, price in price_list.items():
    price_list[product] = round(price * (1 - DISCOUNT), 2)

print_price_list('PRICES AFTER 10% DISCOUNT', price_list)
