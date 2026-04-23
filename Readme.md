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
Requires human approval for payment and shipping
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
Central orchestrator of the workflow
Enforces strict step-by-step execution
Blocks invalid transitions
Aggregates final output
🤖 Domain Agents (Tool-Driven)
Inventory Agent → checks stock
Pricing Agent → calculates price
Payment Agent → handles payment (approval required)
Shipping Agent → confirms address & delivery
🛠️ Tools Layer (Production-Style Design)

Agents do not execute logic directly — they use tools.

Tool Categories:

Inventory tools
Pricing tools
Payment tools
Shipping tools

👉 Ensures:

✅ Safety
✅ Testability
✅ Auditability
✅ Production alignment
⚙️ Tech Stack
Backend: FastAPI
Frontend: React
LLM: Groq (OpenAI-compatible)
Framework: LangChain
Memory: In-memory thread-based checkpointing
Architecture: Supervisor Agent Pattern
📂 Project Structure
.
├── app.py
├── agents/
├── tools/
├── ecommerce-agent-frontend/
│   ├── src/
│   ├── public/
│   └── package.json
├── memory/
├── policies/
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
POST /process_order

Request:

{
  "message": "i want to book a one unit of dell laptop under 60 k",
  "thread_id": "thread_21"
}
🚀 Run Locally
1️⃣ Clone repo
git clone https://github.com/ashu12658/Ecommerce_Supervisor_pattern_repo.git
cd ecommerce_supervisor
2️⃣ Backend setup
pip install -r requirements.txt

Create .env:

GROQ_API_KEY=your_api_key_here

Run backend:

uvicorn app:app --reload

👉 Backend: http://localhost:8000

3️⃣ Frontend setup
cd ecommerce-agent-frontend
npm install
npm start

👉 Frontend: http://localhost:3000

🔗 Frontend–Backend Integration

Frontend communicates with backend via:

POST http://localhost:8000/process_order
