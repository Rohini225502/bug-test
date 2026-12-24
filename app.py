def total_price(items):
    total = 0
    for item in items:
        total += item["price"]
    return totl

print(total_price([{"price": 100}]))
