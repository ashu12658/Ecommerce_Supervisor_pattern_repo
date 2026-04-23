from langchain.tools import tool
import string , random
@tool
def validate_destination(destination: str) -> str:
    """Validate shipping destination type"""
    destination = destination.lower()

    valid_destinations = {
        "local": "Local delivery (Same city) - 2 days",
        "domestic": "Domestic delivery (Same country) - 5 days",
        "international": "International delivery (Different country) - 10-14 days"
    }

    if destination in valid_destinations:
        return f"✓ Destination '{destination}' is VALID - {valid_destinations[destination]}"
    else:
        return f"✗ Invalid destination: {destination}. Valid options: local, domestic, international"


@tool
def calculate_and_show_shipping(destination: str, weight_kg:int) -> str:
    """Calculate shipping and request address confirmation"""
    destination = destination.lower()

    shipping_rates = {
        "local": {"base": 10, "per_kg": 2, "days": 2, "carrier": "Local Courier"},
        "domestic": {"base": 25, "per_kg": 3, "days": 5, "carrier": "FedEx"},
        "international": {"base": 50, "per_kg": 5, "days": "10-14", "carrier": "DHL"},
    }

    if destination not in shipping_rates:
        return f"✗ Invalid destination: {destination}"

    if weight_kg <= 0:
        return f"✗ Invalid weight: {weight_kg}kg"

    rate = shipping_rates[destination]
    base_cost = rate["base"]
    weight_surcharge = weight_kg * rate["per_kg"]
    total_cost = base_cost + weight_surcharge
    delivery_days = rate["days"]

    return f"""📦 SHIPPING ARRANGEMENT - ADDRESS CONFIRMATION REQUIRED

Destination: {destination.upper()}
Package Weight: {weight_kg} kg
Delivery Time: {delivery_days} business days

Cost Breakdown:
- Base Shipping: ${base_cost:.2f}
- Weight Surcharge: {weight_kg}kg × ${rate['per_kg']}/kg = ${weight_surcharge:.2f}
- Total Shipping: ${total_cost:.2f}

Shipping Details:
- Carrier: {rate['carrier']}
- Pickup: Tomorrow
- In Transit: {delivery_days} business days
- Insurance: Optional (+$5)

Additional Options:
- Priority Shipping: +$10.00 (1-2 days faster)
- Signature Required: +$3.00

⚠️ PLEASE CONFIRM YOUR DELIVERY ADDRESS:
Is your delivery address correct? (YES/NO)

Your address should include:
- Full name
- Street address
- City, State, ZIP code
- Phone number

Instructions:
- Reply: YES if address is correct
- Reply: NO to provide correct address
- Reply: CHANGE to modify shipping type"""


@tool
def generate_tracking_after_confirmation(destination: str, weight_kg: int, address_confirmed: str) -> str:
    """Generate tracking ONLY after address is confirmed"""
    address_confirmed = address_confirmed.upper().strip()
    destination = destination.lower()

    # Check if address confirmed
    if address_confirmed not in ["YES", "Y", "CONFIRMED"]:
        return f"""❌ SHIPPING ON HOLD

Address not confirmed.

Please provide your delivery address:
1. Full Name:
2. Street Address:
3. City, State, ZIP:
4. Phone Number:

Once confirmed, we'll generate tracking number and ship immediately."""

    # Generate tracking number
    tracking_num = "SHIP-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=12))

    shipping_rates = {
        "local": {"base": 10, "per_kg": 2, "days": 2, "carrier": "Local Courier"},
        "domestic": {"base": 25, "per_kg": 3, "days": 5, "carrier": "FedEx"},
        "international": {"base": 50, "per_kg": 5, "days": "10-14", "carrier": "DHL"},
    }

    rate = shipping_rates[destination]
    total_cost = rate["base"] + (weight_kg * rate["per_kg"])

    return f"""✓ SHIPPING CONFIRMED & ADDRESS VERIFIED

Tracking Number: {tracking_num}
Destination: {destination.upper()}
Package Weight: {weight_kg} kg
Shipping Cost: ${total_cost:.2f}

Shipping Details:
- Carrier: {rate['carrier']}
- Pickup: Tomorrow
- In Transit: {rate['days']} business days
- Estimated Arrival: Within {rate['days']} days

Tracking & Updates:
- Tracking URL: www.ecommerce.com/track/{tracking_num}
- SMS Updates: Enabled
- Email Notifications: Enabled
- Customer Service: support@ecommerce.com

Timeline:
- Order Confirmed: Today
- Picked Up: Tomorrow
- In Transit: {rate['days']} days
- Estimated Delivery: [Date]

Your package is ready to be shipped! 📦🚚

What's Next:
→ You'll receive a shipping confirmation email
→ Tracking updates will be sent via SMS
→ Delivery to your address within {rate['days']} days"""