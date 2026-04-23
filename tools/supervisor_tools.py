from dotenv import load_dotenv
load_dotenv()

from agents.inventory_agent import inventory_agent
from agents.payment_agent import payment_agent
from agents.shipping_agent import shipping_agent
from agents.pricing_agent import pricing_agent
from langchain.tools import tool , ToolRuntime
from langchain_core.messages import BaseMessage

@tool
def call_inventory_agent(product_id: str, quantity, runtime: ToolRuntime) -> str:
    """Check inventory availability for a product."""
    original_user_message = next(
        (m for m in runtime.state["messages"] if m.type == "human"),
        None
    )

    user_text = original_user_message.content if original_user_message else ""

    result = inventory_agent.invoke({
        "messages": [{
            "role": "user",
            "content": f"Check based on user request: '{user_text}'. Now check {quantity} units of {product_id}."
        }]
    })

    out = result["messages"][-1]
    return out.content if isinstance(out, BaseMessage) else str(out)


@tool
def call_pricing_agent(product_id: str, quantity: int, runtime: ToolRuntime) -> str:
    """Get pricing information for a product."""
    original_user_message = next(
        (m for m in runtime.state["messages"] if m.type == "human"),
        None
    )

    user_text = original_user_message.content if original_user_message else ""

    result = pricing_agent.invoke({
        "messages": [{
            "role": "user",
            "content": f"Use user's request: '{user_text}'. Get price for {quantity} units of {product_id}."
        }]
    })

    out = result["messages"][-1]
    return out.content if isinstance(out, BaseMessage) else str(out)

@tool
def call_payment_agent(amount: float, customer_id: str, runtime: ToolRuntime) -> str:
    """Process payment for a customer."""
    original_user_message = next(
        (m for m in runtime.state["messages"] if m.type == "human"),
        None
    )

    user_text = original_user_message.content if original_user_message else ""

    result = payment_agent.invoke({
        "messages": [{
            "role": "user",
            "content": f"User said: '{user_text}'. Process ${amount} payment for customer {customer_id}."
        }]
    })

    out = result["messages"][-1]
    return out.content if isinstance(out, BaseMessage) else str(out)

@tool
def call_shipping_agent(product_id: str, address: str, runtime: ToolRuntime) -> str:
    """Arrange shipping for a product."""
    original_user_message = next(
        (m for m in runtime.state["messages"] if m.type == "human"),
        None
    )

    user_text = original_user_message.content if original_user_message else ""

    result = shipping_agent.invoke({
        "messages": [{
            "role": "user",
            "content": f"User context: '{user_text}'. Ship {product_id} to {address}."
        }]
    })

    out = result["messages"][-1]
    return out.content if isinstance(out, BaseMessage) else str(out)
