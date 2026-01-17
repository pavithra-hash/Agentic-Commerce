import json
import streamlit as st

from agent.extract_features import (
    extract_warranty_years,
    extract_return_days,
    extract_shipping_days
)
from agent.recommender import recommend_product

st.set_page_config(page_title="Agentic Commerce", layout="centered")

st.title("🛒 Agentic Commerce")
st.write("AI-powered product comparison and recommendation")

# Load product data
with open("data/products.json") as f:
    raw_products = json.load(f)

processed_products = []

for p in raw_products:
    processed_products.append({
    "name": p["name"],
    "price": p["price"],
    "warranty_years": extract_warranty_years(p["warranty_text"]),
    "return_days": extract_return_days(p["return_policy_text"]),
    "shipping_days": extract_shipping_days(p["shipping_text"])
})

st.subheader("Choose your priority")
priority = st.selectbox(
    "What matters most to you?",
    ["Balanced", "Cheapest", "Fastest Delivery"]
)

if st.button("Recommend Best Product"):
    best, all_products = recommend_product(processed_products,priority)

    st.success(f"✅ Recommended: {best['name']}")
    st.write("### Why this product?")
    st.write(best["details"])
