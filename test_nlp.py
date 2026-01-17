from agent.extract_features import (
    extract_warranty_years,
    extract_return_days,
    extract_shipping_days
)

sample_warranty = "Includes a 2 year warranty. Warranty does not cover physical damage."
sample_return = "Easy 30 day return policy available."
sample_shipping = "Delivered within 3 to 4 days."

print("Warranty years:", extract_warranty_years(sample_warranty))
print("Return days:", extract_return_days(sample_return))
print("Shipping days:", extract_shipping_days(sample_shipping))
