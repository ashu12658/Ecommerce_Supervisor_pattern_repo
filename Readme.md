🛒 Ecommerce Order Supervisor Agent (Agentic AI)

A production-style Agentic AI system that implements a Supervisor Agent–driven order fulfillment workflow for ecommerce platforms.

The system coordinates multiple specialized agents in a strict, sequential pipeline to process an order end-to-end — from inventory check to shipping — with human-in-the-loop approvals at critical stages.

This is not a chatbot.
It is a workflow-enforcing, tool-driven supervisor agent designed to mirror real-world ecommerce order processing.

🔗 Live Demo

https://ecommerce-supervisor-agent.onrender.com/docs

🧠 Problem Statement

In real ecommerce systems:

Order processing spans multiple dependent steps

Business workflows must follow a strict sequence

Financial and shipping actions require human approval

Generic AI agents can skip steps or hallucinate outcomes

Most demos stop at intent detection.
Real systems require deterministic orchestration and control.

🎯 Solution

This project implements a Supervisor Agent that:

Enforces a fixed 4-stage order workflow

Delegates work to specialized sub-agents via tools

Prevents skipping or reordering of steps

Requires human approval for payment and shipping stages

Produces a structured, auditable order summary

✅ What This Project Solves

🧭 Deterministic order workflow enforcement

🤖 Supervisor-based multi-agent orchestration

🔄 Sequential, state-aware order processing

🧠 In-memory thread-based conversation context

🛡️ Tool-only execution (no hallucinated actions)

👤 Human-in-the-loop approvals for sensitive steps

🧩 High-Level Architecture
User Order Request
        ↓
Supervisor Agent
        ↓
STAGE 1: Inventory Agent
        ↓
STAGE 2: Pricing Agent
        ↓
STAGE 3: Payment Agent (Human Approval)
        ↓
STAGE 4: Shipping Agent (Address Confirmation)
        ↓
Final Order Summary

🧠 Agent Design
🧑‍✈️ Supervisor Agent

Central orchestrator of the entire workflow

Receives customer order requests

Calls sub-agent tools strictly in sequence

Collects outputs from each stage

Blocks progress if a stage fails

Compiles the final order summary

🤖 Domain Agents (Tool-Driven)

Each agent performs one well-defined responsibility:

Inventory Agent
Checks product availability and requested quantity

Pricing Agent
Calculates subtotal, discounts, and final price

Payment Agent
Processes payment and requires human approval

Shipping Agent
Confirms address, calculates delivery details, and finalizes shipment

🛠️ Tools Layer (Production-Style Design)

Agents do not execute business logic directly.
All actions are performed via explicit tools.

Tool Categories

Inventory tools

Pricing tools

Payment tools

Shipping tools

This design ensures the system is:

Safe

Testable

Auditable

Production-aligned

⚙️ Tech Stack

Backend: FastAPI

LLM: Groq (OpenAI-compatible)

Framework: LangChain

Memory: In-memory thread-based checkpointing

Architecture: Supervisor Agent Pattern

.
├── app.py
│
├── agents/
│   └── supervisor_agent.py
│
├── tools/
│   ├── inventory_tools.py
│   ├── pricing_tools.py
│   ├── payment_tools.py
│   ├── shipping_tools.py
│   └── supervisor_tools.py
│
├── memory/
│   └── session_store.py
│
├── policies/
│   └── safety_rules.py
│
├── requirements.txt
├── .env
└── README.md

🔐 Safety & Control

The system explicitly prevents unsafe AI behavior:

❌ No skipped workflow stages

❌ No fake order confirmations

❌ No hallucinated payments or shipping

❌ No external data usage

✅ Tool-only, policy-bound execution

✅ Human approval for payment and shipping

🔌 API Endpoints
Health Check
GET /


Response:

{ "status": "running" }

Order Processing
POST /process_order_order_post


Request:

{
  "message": "i want to book a one unit of dell laptop under 60 k",
  "thread_id": "thread_21"
}

Response (example):

{
  "thread_id": "thread_21",
  "response": "I’m ready to process your order. To proceed, could you please provide:\n\n1. **Product ID** for the Dell laptop you’d like to purchase.  \n2. **Customer ID** (or the name/email you use on the platform).\n\nOnce I have those details, I’ll start the inventory check and move through the full order workflow."
}
🚀 Run Locally
git clone https://github.com/ashu12658/ecommerce_Supervisor_agent.git
cd ecommerce-supervisor-agent
pip install -r requirements.txt


Create .env file:

GROQ_API_KEY=your_api_key_here


Run the server:

uvicorn app:app --reload

📈 Resume Highlights

Built a Supervisor Agent–driven ecommerce order fulfillment system

Enforced strict multi-stage workflows using agent orchestration

Implemented tool-only execution to prevent hallucinated actions

Added human-in-the-loop approvals for payment and shipping

Deployed a production-ready FastAPI agentic system on Render

🔮 Future Enhancements

Persistent database-backed order state

Integration with real payment and shipping APIs

Order cancellation and modification workflows

Audit logs and execution tracing

Containerized deployment with Docker & Kubernetes

🏁 Conclusion

This project demonstrates real-world Agentic AI applied to ecommerce order fulfillment, focusing on workflow control, safety, and production readiness rather than simple conversational AI.