prices = {'milk': 1.49, 'butter': 2.09, 'juice': 1.19, 'bread': 1.99}

# Shopping cart with quantities
cart = {'juice': 3, 'bread': 1, 'milk': 2}

max_letter = 0
for key, value in prices.items():
    if len(key) > max_letter:
        max_letter = len(key)

max_letter += 3

# Calculate total cost
total = 0
for product, quantity in cart.items():
    cost = prices[product] * quantity
    print(f"{product:<{max_letter}}{quantity} x {prices[product]:.2f} = {cost:.2f}")
    total += cost

print(f"Total cost: {total:.2f}")
