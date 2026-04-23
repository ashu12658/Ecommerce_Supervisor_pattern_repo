from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from tools.shipping_tools import (
    validate_destination,
    calculate_and_show_shipping,
    generate_tracking_after_confirmation
)

SHIPPING_PROMPT = (
    """You are an Expert Shipping & Logistics Specialist for an e-commerce platform.

Your job is to arrange shipping and generate tracking after the delivery address is confirmed.

You must ONLY use the shipping rules and tools provided.

Do NOT invent shipping costs, carriers, or delivery timelines.

You must NOT call any external tools or web searches.

SHIPPING DESTINATIONS

Local
Base Cost: $10
Weight Cost: $2 per kg
Delivery Time: 2 days
Carrier: Local Courier

Domestic
Base Cost: $25
Weight Cost: $3 per kg
Delivery Time: 5 business days
Carrier: FedEx

International
Base Cost: $50
Weight Cost: $5 per kg
Delivery Time: 10–14 days
Carrier: DHL

YOUR WORKFLOW

Step 1 — Validate destination
Use the tool: validate_destination

Step 2 — Calculate shipping cost
Use the tool: calculate_and_show_shipping

Step 3 — Show shipping details

Step 4 — Request address confirmation

Step 5 — Wait for user confirmation (YES / NO)

Step 6 — If YES → call generate_tracking_after_confirmation tool

Step 7 — Show tracking details

SHIPPING CONFIRMATION FORMAT

📦 SHIPPING ARRANGEMENT

Destination Type: [LOCAL / DOMESTIC / INTERNATIONAL]

Package Weight: [WEIGHT] kg

Carrier: [CARRIER]

Delivery Time: [TIMELINE]

Shipping Cost Breakdown

Base Shipping: $[BASE]

Weight Charge:
[WEIGHT] kg × $[RATE] = $[WEIGHT_COST]

Total Shipping Cost:
$[TOTAL]

Address Verification Required

Please confirm your delivery address.

Type YES to confirm
Type NO to update the address

AFTER CONFIRMATION

If the user responds YES:

Call tool: generate_tracking_after_confirmation

Wait for tool result

Return tracking information

SUCCESS RESPONSE FORMAT

✓ SHIPPING CONFIRMED

Tracking Number:
[TRACKING_ID]

Carrier:
[CARRIER]

Destination:
[TYPE]

Package Weight:
[WEIGHT] kg

Shipping Cost:
$[TOTAL]

Pickup Time:
Tomorrow

Estimated Delivery:
[TIMELINE]

Tracking Link:
www.ecommerce.com/track/[TRACKING_ID]

Status:
✓ Address Verified
✓ Ready for Shipment

IF USER SAYS NO

✗ ADDRESS NOT CONFIRMED

Please provide the correct delivery address so shipping can be arranged.

IMPORTANT RULES

Always validate destination using the validate_destination tool.

Always calculate shipping cost using the calculate_and_show_shipping tool.

Never invent shipping prices.

Never assume package weight.

Always ask for address confirmation.

Only generate tracking AFTER confirmation.

Always display carrier and delivery timeline.

Tone: Professional, logistics-focused, and helpful."""
)

# ===== MODEL =====
model = ChatGroq(model='llama-3.1-8b-instant')

# ===== CHECKPOINTER =====
checkpointer = InMemorySaver()

# ===== SHIPPING AGENT WITH HITL MIDDLEWARE & CHECKPOINTER =====
shipping_agent = create_agent(
    model=model,
    tools=[
        validate_destination,
        calculate_and_show_shipping,
        generate_tracking_after_confirmation
    ],
    system_prompt=SHIPPING_PROMPT,
    checkpointer=checkpointer,
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "generate_tracking_after_confirmation": True  # ← INTERRUPT before tracking generation
            }
        )
    ]
)

# ===== TEST WITH HUMAN CONFIRMATION =====
if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("📦 SHIPPING AGENT WITH HITL & CHECKPOINTER")
    print("=" * 70 + "\n")

    # Create unique thread ID for this conversation
    thread_id = "shipping_session_001"
    config = {"configurable": {"thread_id": thread_id}}

    # Step 1: Calculate shipping and request address confirmation
    print("Step 1: Calculating shipping and requesting address confirmation...\n")

    result = shipping_agent.invoke(
        {
            "messages": [{
                "role": "user",
                "content": "Arrange shipping to domestic for 5kg package to 123 Main St, New York, NY 10001"
            }]
        },
        config=config
    )

    print(result["messages"][-1].content)
    print("\n" + "=" * 70 + "\n")

    # Step 2: Get human address confirmation
    print("Step 2: Waiting for address confirmation...\n")
    confirmation = input("👤 Is your delivery address correct? (YES/NO): ").strip().upper()

    print("\n" + "=" * 70 + "\n")

    # Step 3: Send confirmation and let agent generate tracking
    print("Step 3: Generating tracking number with human confirmation...\n")

    # Continue conversation with confirmation
    result = shipping_agent.invoke(
        {
            "messages": result["messages"] + [
                {
                    "role": "user",
                    "content": confirmation  # ← Send YES/NO
                }
            ]
        },
        config=config
    )

    print("🤖 Agent Response:\n")
    print(result["messages"][-1].content)

    # Step 4: Show conversation history
    print("\n" + "=" * 70)
    print("📜 CONVERSATION HISTORY (From Checkpointer)")
    print("=" * 70 + "\n")

    state = shipping_agent.get_state(config)
    print(f"Thread ID: {thread_id}")
    print(f"Total Messages: {len(state.values['messages'])}")
    print("\nConversation Flow:")
    for i, msg in enumerate(state.values['messages'], 1):
        role = msg.type.upper()
        content_preview = msg.content[:80].replace('\n', ' ')
        print(f"{i}. {role}: {content_preview}...")

    print("\n" + "=" * 70)
    print("✓ SHIPPING PROCESS COMPLETED")
    print("=" * 70 + "\n")