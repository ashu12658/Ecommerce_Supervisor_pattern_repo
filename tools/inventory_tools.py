# from langchain.tools import tool
# from langchain.tools import ToolRuntime
#
# # Mock inventory database
# INVENTORY_DB = {
#     "laptop": 50,
#     "phone": 100,
#     "tablet": 30,
# }
#
#
# # ===== SINGLE MOCK TOOL =====
# @tool
# def check_inventory(product_id: str, quantity: int,runtime:ToolRuntime) -> str:
#     """Check if product is in stock"""
#     product_id = product_id.lower()
#
#     if product_id not in INVENTORY_DB:
#         return f"✗ Product '{product_id}' not found"
#
#     stock = INVENTORY_DB[product_id]
#
#     if stock >= quantity:
#         return f"✓ {product_id}: {quantity} units available (Stock: {stock})"
#     else:
#         return f"✗ {product_id}: Only {stock} units available, need {quantity}"


from langchain.tools import tool
from difflib import get_close_matches

# ===== SAMPLE INVENTORY =====
SAMPLE_INVENTORY = {
    "Laptop - Dell Inspiron 15": {"price": 750, "stock": 25, "id": "LAP001"},
    "Laptop - HP Pavilion 14": {"price": 850, "stock": 15, "id": "LAP002"},
    "Laptop - MacBook Air": {"price": 1200, "stock": 5, "id": "LAP003"},
    "Phone - iPhone 14": {"price": 999, "stock": 10, "id": "PHN001"},
    "Phone - Samsung Galaxy S23": {"price": 899, "stock": 20, "id": "PHN002"},
    "Phone - Xiaomi Redmi Note 12": {"price": 299, "stock": 50, "id": "PHN003"},
    "Tablet - iPad 10th Gen": {"price": 499, "stock": 8, "id": "TAB001"},
    "Tablet - Samsung Galaxy Tab S8": {"price": 599, "stock": 12, "id": "TAB002"},
    "Tablet - Lenovo Tab P11": {"price": 249, "stock": 18, "id": "TAB003"},
}

# ===== TOOL: CHECK INVENTORY =====
@tool
def check_inventory(product_name: str, quantity: int) -> str:
    """check the availability of products"""
    # Case-insensitive exact match
    for key in SAMPLE_INVENTORY:
        if key.lower() == product_name.lower():
            product = SAMPLE_INVENTORY[key]
            remaining_stock = product["stock"] - quantity
            status = "✓ AVAILABLE" if remaining_stock >= 0 else "✗ OUT OF STOCK"
            alt_products = [
                k for k in SAMPLE_INVENTORY if k.lower() != key.lower()
            ]
            return (
                f"✓ INVENTORY CHECK COMPLETE\n\n"
                f"Product: {key} (ID: {product['id']})\n"
                f"Requested Quantity: {quantity} units\n"
                f"Current Stock: {product['stock']} units\n"
                f"Status: {status}\n"
                f"Remaining Stock After Order: {max(remaining_stock, 0)} units\n"
                f"Alternative Products: {', '.join(alt_products) if remaining_stock < 0 else 'None needed'}"
            )

    # Fuzzy match if no exact match
    matches = get_close_matches(product_name, SAMPLE_INVENTORY.keys(), n=1, cutoff=0.6)
    if matches:
        key = matches[0]
        product = SAMPLE_INVENTORY[key]
        remaining_stock = product["stock"] - quantity
        status = "✓ AVAILABLE" if remaining_stock >= 0 else "✗ OUT OF STOCK"
        alt_products = [k for k in SAMPLE_INVENTORY if k.lower() != key.lower()]
        return (
            f"⚠️ INVENTORY CHECK (Closest Match)\n\n"
            f"Product: {key} (ID: {product['id']})\n"
            f"Requested Quantity: {quantity} units\n"
            f"Current Stock: {product['stock']} units\n"
            f"Status: {status}\n"
            f"Remaining Stock After Order: {max(remaining_stock,0)} units\n"
            f"Alternative Products: {', '.join(alt_products) if remaining_stock < 0 else 'None needed'}"
        )

    return f"✗ Product '{product_name}' not found in inventory."
