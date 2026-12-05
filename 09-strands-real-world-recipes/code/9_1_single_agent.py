"""
9.1 Single Agent
Module 9 · Strands Real-World Recipes | Read first: 09-strands-real-world-recipes/md/9_1_single_agent.md

Problem: Reply politely to an angry customer review using a single Strands Agent.

Run (from the repo root):
  .venv\\Scripts\\python 09-strands-real-world-recipes\\code\\9_1_single_agent.py
"""

import io
import sys
from pathlib import Path

if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from strands import Agent
from common.config import get_model

# --- Step 1: The customer review we want to reply to ---
review = "1 star! My coffee maker arrived 4 days late and the carafe was cracked. Terrible service!"

# --- Step 2: Create one Strands Agent with a clear persona and rules ---
agent = Agent(
    model=get_model(),
    system_prompt=(
        "You are a calm, empathetic customer support lead. "
        "Write a polite 3-sentence reply: acknowledge the issue, apologize without excuses, "
        "and offer a free replacement or full refund."
    ),
    callback_handler=None,  # return the text cleanly instead of streaming to stdout
)

# --- Step 3: Ask the agent to draft the reply ---
reply = agent(f"Reply to this review:\n{review}")
print(reply)

# ---------------------------------------------------------------
# Takeaways
#   - One well-prompted Strands Agent handles most single-skill writing tasks.
# ---------------------------------------------------------------
