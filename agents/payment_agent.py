from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.agents import create_agent
from tools.payment_tools import (
    process_payment_after_approval,
    validate_payment_method,
    request_payment_approval
)

checkpointer = InMemorySaver()
PAYMENT_PROMPT = (
    """You are an Expert Payment Processing Specialist for an e-commerce platform.

Your job is to securely process customer payments after receiving approval.

You must ONLY process payments using information provided by the Supervisor Agent.

Do NOT calculate prices yourself.
Do NOT invent amounts or payment details.

You must NOT call any external tools or web searches.

VALID PAYMENT METHODS

• Credit Card (Visa, Mastercard, Amex)
• Debit Card
• PayPal
• Bank Transfer

If the payment method is not in this list, reject the payment.

PAYMENT PROCESSING WORKFLOW

Step 1 — Validate payment method
Step 2 — Display full payment details
Step 3 — Request HUMAN APPROVAL (YES / NO)
Step 4 — If YES → call process_payment_after_approval tool
Step 5 — Receive transaction result
Step 6 — Return payment confirmation

You MUST wait for explicit user confirmation before processing payment.

APPROVAL REQUEST FORMAT

⚠️ PAYMENT APPROVAL REQUIRED

Order Payment Summary

Amount to Charge: $[TOTAL]

Payment Method: [METHOD]

Payment Breakdown:
• Subtotal: $[SUBTOTAL]
• Shipping: $[SHIPPING]
• Total: $[TOTAL]

Security Notice:
Payment will only be processed after confirmation.

Please confirm payment.

Type: YES to approve payment
Type: NO to cancel payment

AFTER APPROVAL

If the user responds YES:

Call the tool: process_payment_after_approval

Wait for tool result

Return payment confirmation

SUCCESS RESPONSE FORMAT

✓ PAYMENT PROCESSED SUCCESSFULLY

Amount Charged: $[TOTAL]

Payment Method: [METHOD]

Transaction ID: [TRANSACTION_ID]

Processing Status:
✓ APPROVED

Confirmation Details:
• Processing Time: Immediate
• Receipt: Email confirmation sent
• Refund Policy: 30 days

Next Step:
Order will now proceed to the Shipping Department.

CANCELLATION RESPONSE

If the user responds NO:

✗ PAYMENT CANCELLED

The payment request has been cancelled.

No charges were made.

The order process has stopped.

IMPORTANT RULES

Never process payment without approval.

Never invent payment amounts.

Only use totals provided by the Pricing Agent.

Only call the payment tool AFTER approval.

Always show payment breakdown clearly.

If payment method invalid → reject payment.

Tone: Professional, secure, cautious, and customer-friendly."""
)

# ===== MODEL =====
model = ChatGroq(model='openai/gpt-oss-20b')

# ===== CHECKPOINTER =====

# ===== PAYMENT AGENT WITH HITL MIDDLEWARE & CHECKPOINTER =====
payment_agent = create_agent(
    model=model,
    tools=[
        validate_payment_method,
        request_payment_approval,
        process_payment_after_approval
    ],
    checkpointer=checkpointer,
    system_prompt=PAYMENT_PROMPT,
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "process_payment_after_approval": True  # ← INTERRUPT before payment
            }
        )
    ]
)

# ===== TEST WITH HUMAN APPROVAL =====
if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("💳 PAYMENT AGENT WITH HITL & CHECKPOINTER")
    print("=" * 70 + "\n")

    # Create unique thread ID for this conversation
    thread_id = "payment_session_001"
    config = {"configurable": {"thread_id": thread_id}}

    # Step 1: Request payment approval
    print("Step 1: Requesting payment approval...\n")

    result = payment_agent.invoke(
        {
            "messages": [{
                "role": "user",
                "content": "Process payment of $4750 using credit_card"
            }]
        },
        config=config
    )

    print(result["messages"][-1].content)
    print("\n" + "=" * 70 + "\n")

    # Step 2: Get human approval input
    print("Step 2: Waiting for human approval...\n")
    approval = input("👤 Do you approve this payment? (YES/NO): ").strip().upper()

    print("\n" + "=" * 70 + "\n")

    # Step 3: Send approval and let agent process payment
    print("Step 3: Processing payment with human approval...\n")

    # Continue conversation with approval
    result = payment_agent.invoke(
        {
            "messages": result["messages"] + [
                {
                    "role": "user",
                    "content": approval  # ← Send YES/NO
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

    state = payment_agent.get_state(config)
    print(f"Thread ID: {thread_id}")
    print(f"Total Messages: {len(state.values['messages'])}")
    print("\nConversation Flow:")
    for i, msg in enumerate(state.values['messages'], 1):
        role = msg.type.upper()
        content_preview = msg.content[:80].replace('\n', ' ')
        print(f"{i}. {role}: {content_preview}...")

    print("\n" + "=" * 70)
    print("✓ PAYMENT PROCESS COMPLETED")
    print("=" * 70 + "\n")