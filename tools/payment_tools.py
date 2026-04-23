from langchain.tools import tool
import random
import string

# ===== TOOL 1: VALIDATE PAYMENT METHOD =====
@tool
def validate_payment_method(payment_method: str) -> str:
    """Validate if payment method is accepted"""
    valid_methods = ["credit_card", "debit_card", "paypal", "bank_transfer"]
    payment_method = payment_method.lower()

    if payment_method in valid_methods:
        return f"✓ Payment method '{payment_method}' is VALID and accepted"
    else:
        return f"✗ Payment method '{payment_method}' is NOT accepted. Valid methods: {', '.join(valid_methods)}"

# ===== TOOL 2: REQUEST PAYMENT APPROVAL =====
@tool
def request_payment_approval(amount: float, payment_method: str) -> str:
    """Request human approval before processing payment"""
    payment_method = payment_method.lower()

    valid_methods = ["credit_card", "debit_card", "paypal", "bank_transfer"]

    if payment_method not in valid_methods:
        return f"✗ Invalid payment method: {payment_method}"

    if amount <= 0:
        return f"✗ Invalid amount: ${amount}"

    # Mask card number
    masked_card = "**** **** **** " + str(random.randint(1000, 9999))

    return f"""⚠️ PAYMENT APPROVAL REQUIRED

Amount to Charge: ${amount:.2f}
Payment Method: {payment_method.upper()}
Card/Account: {masked_card if payment_method == 'credit_card' else payment_method}

Payment Details:
- Order Total: ${amount:.2f}
- Processing Fee: FREE
- Final Amount: ${amount:.2f}

Security:
- SSL Encrypted: ✓
- Fraud Protection: ✓
- Secure Connection: ✓

⚠️ AWAITING HUMAN CONFIRMATION
[System paused for human input]

Type YES to approve or NO to cancel"""

# ===== TOOL 3: PROCESS PAYMENT AFTER APPROVAL =====
@tool
def process_payment_after_approval(amount: float, payment_method: str, approval: str = "PENDING") -> str:
    """
    Process payment ONLY after human approval
    ⚠️ HumanInTheLoopMiddleware will interrupt here
    """
    payment_method = payment_method.lower()

    valid_methods = ["credit_card", "debit_card", "paypal", "bank_transfer"]

    if payment_method not in valid_methods:
        return f"✗ Invalid payment method: {payment_method}"

    if amount <= 0:
        return f"✗ Invalid amount: ${amount}"

    # Check if human approved
    if approval.upper() not in ["YES", "Y"]:
        return f"""❌ PAYMENT REJECTED

Human declined the payment request.

Options:
1. Try again with different amount
2. Use different payment method
3. Continue shopping

Please let me know how you'd like to proceed."""

    # Generate transaction ID
    transaction_id = "TXN-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=12))

    return f"""✓ PAYMENT PROCESSED SUCCESSFULLY

Amount Charged: ${amount:.2f}
Payment Method: {payment_method.upper()}
Transaction ID: {transaction_id}
Status: ✓ APPROVED ✓ HUMAN APPROVED

Confirmation Details:
- Processing Time: Immediate
- Receipt: Email sent
- Refund Policy: 30 days available
- Fraud Protection: Enabled
- Support: support@ecommerce.com 24/7

What's Next:
→ Order will proceed to SHIPPING confirmation
→ You will receive tracking number
→ Delivery within 2-14 days

Thank you for your order! 🎉"""