products = [
    {"name": "Хлеб", "price": 15, "discount": 0},
    {"name": "Масло", "price": 50, "discount": 0.05},
    {"name": "Сахар", "price": 60, "discount": 0.07}
]

def calculate_discounted_price(price, discount = 0):
    return price * (1 - discount/100)
for ind in products:
    name = ind["name"]
    price = ind["price"]
    discount= ind["discount", 0]

print (finaly_price)



  