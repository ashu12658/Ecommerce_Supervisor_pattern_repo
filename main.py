from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agents.supervisor_agent import supervisor_agent
import uuid
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(
    title="E-Commerce Supervisor Agent API",
    description="Handles inventory, pricing, payment, and shipping using an agentic workflow",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ---------------------------
# Request & Response Schemas
# ---------------------------

class OrderRequest(BaseModel):
    message: str
    thread_id: str | None = None


class OrderResponse(BaseModel):
    thread_id: str
    response: str

# ---------------------------
# API Endpoint
# ---------------------------

@app.get('/status',status_code=200)
def health_check():
    return {
        "status": "ok",
        "service": "e-commerce-supervisor-agent"
    }


@app.post("/order", response_model=OrderResponse)
def process_order(request: OrderRequest):
    try:
        # Thread ID handling (memory / persistence)
        thread_id = request.thread_id or f"thread_{uuid.uuid4().hex[:8]}"
        config = {"configurable": {"thread_id": thread_id}}

        # Invoke supervisor agent
        result = supervisor_agent.invoke(
            {"messages": [{"role": "user", "content": request.message}]},
            config
        )

        # Extract agent response
        if "messages" not in result or not result["messages"]:
            raise HTTPException(status_code=500, detail="No response from agent")

        last_message = result["messages"][-1]

        if hasattr(last_message, "content"):
            response_text = last_message.content
        else:
            response_text = last_message.get("content", str(last_message))

        return OrderResponse(
            thread_id=thread_id,
            response=response_text
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
