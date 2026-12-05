"""
8.2 Containers & FastAPI Serving
Module 8 · Strands AWS Deployment | Read first: 08-strands-aws-deployment/md/8_2_agentcore_and_containers.md

What you'll learn:
  - How to wrap a Strands Agent in FastAPI with JSON (/invoke) and SSE (/stream) routes.

Run as server:
  .venv\\Scripts\\uvicorn 08-strands-aws-deployment.code.8_2_fastapi_server:app --port 8000
Or run quick smoke test:
  .venv\\Scripts\\python 08-strands-aws-deployment\\code\\8_2_fastapi_server.py
"""

import io
import sys
from pathlib import Path

if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from strands import Agent
from common.config import get_model

# --- Step 1: Create the FastAPI app and shared model once at startup ---
app = FastAPI(title="Strands Agent Service")
MODEL = get_model()


# --- Step 2: Define the incoming JSON request schema ---
class PromptRequest(BaseModel):
    prompt: str


# --- Step 3: Standard request/response endpoint ---
@app.post("/invoke")
def invoke_agent(req: PromptRequest) -> dict[str, str]:
    """Run the Strands agent synchronously and return the full answer as JSON."""
    agent = Agent(model=MODEL, system_prompt="Be helpful and concise.", callback_handler=None)
    return {"response": str(agent(req.prompt))}


# --- Step 4: Real-time Server-Sent Events (SSE) streaming endpoint ---
@app.post("/stream")
async def stream_agent(req: PromptRequest) -> StreamingResponse:
    """Stream tokens back to the browser/client as they are generated."""
    agent = Agent(model=MODEL, system_prompt="Be helpful and concise.", callback_handler=None)

    async def event_generator():
        async for event in agent.stream_async(req.prompt):
            if "data" in event:
                yield f"data: {event['data']}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")


# --- Step 5: Direct smoke test when run with `python ...` ---
if __name__ == "__main__":
    print("Running /invoke handler directly...")
    out = invoke_agent(PromptRequest(prompt="Explain containers on AWS in one sentence."))
    print(out)

# ---------------------------------------------------------------
# Takeaways
#   - FastAPI + stream_async() is ready for Docker, ECS, or Bedrock AgentCore.
# ---------------------------------------------------------------
