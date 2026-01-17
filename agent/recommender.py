def recommend_product(products, priority="Balanced"):
    scored_products = []

    for p in products:
        score = 0

        if priority == "Cheapest":
            score += max(0, 1000 - p["price"])

        elif priority == "Fastest Delivery":
            score += max(0, 50 - p["shipping_days"] * 5)

        else:  # Balanced
            score += max(0, 1000 - p["price"])
            score += p["warranty_years"] * 200
            score += p["return_days"] * 5
            score += max(0, 50 - p["shipping_days"] * 5)

        scored_products.append({
            "name": p["name"],
            "score": score,
            "details": p
        })

    scored_products.sort(key=lambda x: x["score"], reverse=True)

    return scored_products[0], scored_products
