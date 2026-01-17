from agent.recommender import recommend_product

products = [
    {
        "name": "Bottle A",
        "price": 499,
        "warranty_years": 1,
        "return_days": 7,
        "shipping_days": 5
    },
    {
        "name": "Bottle B",
        "price": 699,
        "warranty_years": 2,
        "return_days": 30,
        "shipping_days": 3
    }
]

best, all_products = recommend_product(products)

print("Recommended product:", best["name"])
print("Score:", best["score"])
