import json

with open("./data/products.json", "r") as file:
    products = json.load(file)

for product in products:
    print(product["name"], "-", product["price"])
