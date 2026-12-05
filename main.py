products = [
    {"name": "Хлеб", "price": 15, "discount": 0},
    {"name": "Масло", "price": 50, "discount": 0.05},
    {"name": "Сахар", "price": 60, "discount": 0.07}
]
names = []
prices = []
def calculate_discounted_price(price, discount = 0):
    return price * (1 - discount)
for ind in products:
    name = ind["name"]
    price = ind["price"]
    discount= ind["discount"]
    names.append(name)
    prices.append(calculate_discounted_price(price=price, discount=discount))
print (names)
print (prices)
calculate_discounted_price(price=50, discount=0.1)
print (calculate_discounted_price(price=50, discount=0.1))