"""
7.2 Swarm (Autonomous Handoffs)
Module 7 · Strands Multi-Agent Swarm & Graph | Read first: 07-strands-multi-agent-swarm-and-graph/md/7_2_swarm.md

What you'll learn:
  - How to build a peer-to-peer Strands Swarm where agents hand off work dynamically.

Run (from the repo root):
  .venv\\Scripts\\python 07-strands-multi-agent-swarm-and-graph\\code\\7_2_swarm.py
"""

import io
import sys
from pathlib import Path

# Make sure Windows consoles can print UTF-8 characters cleanly
if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(encoding="utf-8")

# Add repo root to sys.path so `common.config` can be imported from anywhere
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from strands import Agent
from strands.multiagent import Swarm
from common.config import get_model

# --- Step 1: Load the shared LLM model (Bedrock, OpenAI, or Ollama) ---
model = get_model()

# --- Step 2: Create named specialist Agents ---
# Each agent in a Swarm MUST have a unique `name` so peers can hand off to it.
triage = Agent(
    name="triage",
    model=model,
    system_prompt=(
        "You are the front-desk triage agent. Never solve the issue yourself; "
        "always hand off to `billing_specialist` for invoices/refunds or `tech_support` for errors/bugs."
    ),
)

billing_specialist = Agent(
    name="billing_specialist",
    model=model,
    system_prompt="You handle invoices, refunds, and subscription charges concisely.",
)

tech_support = Agent(
    name="tech_support",
    model=model,
    system_prompt="You diagnose application errors and give concise troubleshooting steps.",
)

# --- Step 3: Group the agents into a Swarm ---
# `entry_point` is the first agent that sees the user's request.
# `max_handoffs` and `max_iterations` prevent infinite back-and-forth loops.
swarm = Swarm(
    [triage, billing_specialist, tech_support],
    entry_point=triage,
    max_handoffs=5,
    max_iterations=10,
)

# --- Step 4: Run the Swarm ---
# `triage` will read the message and automatically hand off to `tech_support`.
result = swarm("Our checkout API is returning 502 Bad Gateway errors after deployment.")

# --- Step 5: Inspect the outcome ---
last_agent_id = result.node_history[-1].node_id
print(f"\nSwarm status: {result.status}")
print(f"Handled by: {last_agent_id}")
print(f"Final result:\n{result.results[last_agent_id].result}")

# ---------------------------------------------------------------
# Takeaways
#   - Swarm enables emergent, peer-to-peer handoffs between named agents.
#   - Always set max_handoffs / max_iterations as safety bounds.
# ---------------------------------------------------------------
