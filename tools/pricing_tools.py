from langchain.tools import tool

# ===== PRICING TOOL =====
@tool
def calculate_price_with_discount(product_id: str, quantity: int) -> str:
    """Calculate price with volume discount"""
    product_id = product_id.lower()

    # Product prices
    prices = {
        "laptop": 1000,
        "phone": 500,
        "tablet": 300,
    }

    if product_id not in prices:
        return f"✗ Product '{product_id}' not found"

    unit_price = prices[product_id]
    subtotal = unit_price * quantity

    # Apply discount
    if quantity >= 10:
        discount_percent = 10
    elif quantity >= 5:
        discount_percent = 5
    else:
        discount_percent = 0

    discount_amount = subtotal * (discount_percent / 100)
    final_total = subtotal - discount_amount

    return f"""✓ PRICE CALCULATED

Product: {product_id.upper()}
Unit Price: ${unit_price}
Quantity: {quantity} units
Subtotal: ${subtotal}

Discount: {discount_percent}% = -${discount_amount:.2f}
Final Total: ${final_total:.2f}

Savings: ${discount_amount:.2f}
Per Unit Cost: ${final_total / quantity:.2f}"""