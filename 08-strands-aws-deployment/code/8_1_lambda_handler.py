"""
8.1 AWS Lambda & API Gateway
Module 8 · Strands AWS Deployment | Read first: 08-strands-aws-deployment/md/8_1_aws_lambda_deployment.md

What you'll learn:
  - How to structure a Strands Agent inside an AWS Lambda handler.
  - How to test the Lambda handler locally with a simulated API Gateway event.

Run (from the repo root):
  .venv\\Scripts\\python 08-strands-aws-deployment\\code\\8_1_lambda_handler.py
"""

import io
import json
import sys
from pathlib import Path
from typing import Any

if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from strands import Agent
from strands.vended_tools import http_request
from common.config import get_model

# --- Step 1: Initialize the model OUTSIDE lambda_handler ---
# AWS Lambda reuses the Python process across warm invocations, so creating
# the model client once at module scope avoids cold-start overhead on repeat calls.
MODEL = get_model()


# --- Step 2: Define the AWS Lambda entry point ---
def lambda_handler(event: dict[str, Any], context: Any = None) -> dict[str, Any]:
    """AWS Lambda entry point compatible with API Gateway proxy events."""
    # Parse the JSON request body sent by API Gateway
    body = event.get("body") or "{}"
    payload = json.loads(body) if isinstance(body, str) else body

    prompt = payload.get("prompt", "Hello!")
    session_id = payload.get("session_id", "default")

    # Create a lightweight Agent per request (or attach S3SessionManager for memory)
    agent = Agent(
        model=MODEL,
        tools=[http_request],
        system_prompt="You are a concise cloud assistant.",
        callback_handler=None,
    )
    answer = str(agent(prompt))

    # Return the standard API Gateway HTTP response shape
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"session_id": session_id, "answer": answer}),
    }


# --- Step 3: Local test (simulates an incoming API Gateway POST event) ---
if __name__ == "__main__":
    sample_event = {
        "body": json.dumps({"session_id": "req-101", "prompt": "What is Amazon S3 in 1 sentence?"})
    }
    response = lambda_handler(sample_event)
    print("Simulated API Gateway Response:")
    print(f"Status: {response['statusCode']}")
    print(f"Body: {response['body']}")

# ---------------------------------------------------------------
# Takeaways
#   - Keep model initialization outside lambda_handler for warm-start speed.
#   - Pair with S3SessionManager when you need multi-turn memory in Lambda.
# ---------------------------------------------------------------
