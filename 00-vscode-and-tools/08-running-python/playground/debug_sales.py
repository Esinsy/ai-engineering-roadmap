def apply_discount(price, rate):
    return price * (1 - rate)


orders = [100, 250, 80]
total = 0
for price in orders:
    discounted = apply_discount(price, 0.1)
    total = total + discounted
print("Total after discount:", total)