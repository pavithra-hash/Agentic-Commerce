import re

def extract_warranty_years(text):
    match = re.search(r"(\d+)\s*year", text.lower())
    if match:
        return int(match.group(1))
    return 0

def extract_return_days(text):
    match = re.search(r"(\d+)\s*day", text.lower())
    if match:
        return int(match.group(1))
    return 0

def extract_shipping_days(text):
    match = re.search(r"(\d+)\s*to\s*(\d+)", text.lower())
    if match:
        return int(match.group(2))
    return 7
