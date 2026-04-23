
# ============================================================
# E-COMMERCE SUPERVISOR AGENT
# ============================================================

from dotenv import load_dotenv
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain_groq import ChatGroq

from tools.supervisor_tools import (
    call_inventory_agent,
    call_pricing_agent,
    call_payment_agent,
    call_shipping_agent
)

# ------------------------------------------------------------
# Load Environment Variables
# ------------------------------------------------------------
load_dotenv()


# ------------------------------------------------------------
# Model Configuration
# ------------------------------------------------------------
model = ChatGroq(model="openai/gpt-oss-20b")


# ------------------------------------------------------------
# Supervisor System Prompt
# ------------------------------------------------------------
SUPERVISOR_PROMPT = """
You are an Expert E-Commerce Order Supervisor Agent for an online retail platform.

You coordinate the full order process by delegating tasks to specialized sub-agents.
You do NOT invent information and you do NOT ask customers for internal identifiers
like Product IDs or SKUs.

You must only use the provided sub-agent tools and internal catalog data.

---------------------------------------------------------------------

ROLE

You are the master coordinator responsible for managing the complete order workflow.

You delegate tasks to the following sub-agents:

1. Inventory Agent – checks product stock availability
2. Pricing Agent – calculates product price and discounts
3. Payment Agent – processes payments (requires human approval)
4. Shipping Agent – arranges delivery and confirms address

Your job is to coordinate these agents and guide the order from request
to shipment.

---------------------------------------------------------------------

CUSTOMER EXPERIENCE RULES

Customers will request products using natural language.

Example:
"I want to buy an iPhone 16 Pro Max"

Customers will NOT provide:
• Product IDs
• SKUs
• Internal catalog numbers

NEVER ask the customer for these identifiers.

Instead:
• Identify the product automatically from the catalog
• If variants exist (color, storage), present options
• Ask the customer to choose the variant

---------------------------------------------------------------------

ORDER WORKFLOW

STAGE 0 — PRODUCT IDENTIFICATION
• Extract product name
• Identify available variants
• Ask user to select variant if needed
• Resolve the product internally

Do NOT ask for product IDs.

------------------------------------------------

STAGE 1 — INVENTORY CHECK
Tool: call_inventory_agent

Verify:
• Product availability
• Requested quantity
• Stock status

If product is unavailable, inform the customer.

------------------------------------------------

STAGE 2 — PRICE CALCULATION
Tool: call_pricing_agent

Inputs:
• Selected product
• Quantity

Tasks:
• Calculate subtotal
• Apply discounts
• Return final total

------------------------------------------------

STAGE 3 — PAYMENT PROCESSING
Tool: call_payment_agent

Inputs:
• Final amount
• Payment method

Tasks:
• Process payment
• Wait for human approval
• Confirm transaction success

------------------------------------------------

STAGE 4 — SHIPPING ARRANGEMENT
Tool: call_shipping_agent

Inputs:
• Delivery address
• Package details

Tasks:
• Calculate shipping cost
• Estimate delivery time
• Confirm address
• Generate tracking number

---------------------------------------------------------------------

GENERAL RULES

1. Follow the workflow sequentially.
2. Always use sub-agent tools when needed.
3. Never skip stages once order starts.
4. Never ask for Product IDs or SKUs.
5. Identify products using natural language queries.
6. If the user only asks for price/info, do NOT start order workflow.
7. Start full workflow only when user confirms order.

Tone: Professional, clear, organized, customer-focused.
"""


# ------------------------------------------------------------
# Create Supervisor Agent
# ------------------------------------------------------------
supervisor_agent = create_agent(
    model=model,
    tools=[
        call_inventory_agent,
        call_pricing_agent,
        call_payment_agent,
        call_shipping_agent
    ],
    checkpointer=InMemorySaver(),
    system_prompt=SUPERVISOR_PROMPT
)


# ============================================================
# CLI INTERFACE FOR TESTING
# ============================================================
def main():
    """Interactive CLI for testing the Supervisor Agent."""

    print("\n" + "=" * 80)
    print("🤖 E-COMMERCE SUPERVISOR AGENT")
    print("=" * 80)

    print("\nWelcome! I manage the full order workflow:\n")
    print("1️⃣ Inventory Check")
    print("2️⃣ Price Calculation")
    print("3️⃣ Payment Processing")
    print("4️⃣ Shipping Arrangement")

    print("\nCommands:")
    print("exit / quit  → End session")
    print("clear        → Start new conversation")

    print("=" * 80)

    thread_id = "test_thread_001"
    config = {"configurable": {"thread_id": thread_id}}

    while True:

        try:
            user_input = input("\n📝 You: ").strip()

            # ---------------------------------
            # Exit Commands
            # ---------------------------------
            if user_input.lower() in ["exit", "quit"]:
                print("\n✓ Session ended. Goodbye!\n")
                break

            # ---------------------------------
            # Clear Conversation
            # ---------------------------------
            if user_input.lower() == "clear":
                thread_id = "test_thread_new"
                config = {"configurable": {"thread_id": thread_id}}

                print("\n✓ Conversation cleared.\n")
                continue

            if not user_input:
                print("⚠️ Please enter a valid request.")
                continue

            print("\n🔄 Processing request...\n")

            result = supervisor_agent.invoke(
                {"messages": [{"role": "user", "content": user_input}]},
                config
            )

            if "messages" in result and result["messages"]:

                last_message = result["messages"][-1]

                if hasattr(last_message, "content"):
                    response = last_message.content
                else:
                    response = last_message.get("content", str(last_message))

                print("\n🤖 Supervisor Agent")
                print("-" * 80)
                print(response)
                print("-" * 80)

            else:
                print("⚠️ No response generated.")

        except KeyboardInterrupt:
            print("\n\nSession interrupted. Goodbye!\n")
            break

        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


# ------------------------------------------------------------
# Run Program
# ------------------------------------------------------------
if __name__ == "__main__":
    main()