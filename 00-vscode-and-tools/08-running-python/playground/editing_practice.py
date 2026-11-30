# Practice file for lesson 0.4 (editing text fast)
sales = [
    {"region": "north", "product": "coffee", "units": 12, "price": 3.5},
    {"region": "south", "product": "tea", "units": 7, "price": 2.8},
    {"region": "east", "product": "coffee", "units": 20, "price": 3.5},
    {"region": "west", "product": "juice", "units": 5, "price": 4.0},
    {"region": "west", "product": "juice", "units": 5, "price": 4.0},
    {"region": "west", "product": "juice", "units": 5, "price": 4.0},
    {"region": "west", "product": "juice", "units": 5, "price": 4.0},
    {"region": "west", "product": "juice", "units": 5, "price": 4.0},
]
total_revenue = 0
for row in sales:
    revenue = row["units"] * row["price"]
    total_revenue = total_revenue + revenue

print("Total revenue:", total_revenue)
print(total_revenue)
