"""
9.4 Human in the Loop (HITL)
Module 9 · Strands Real-World Recipes | Read first: 09-strands-real-world-recipes/md/9_4_human_in_the_loop.md

Problem: Draft a customer email with a Strands Agent, but require human approval before sending.

Run (from the repo root):
  .venv\\Scripts\\python 09-strands-real-world-recipes\\code\\9_4_human_in_the_loop.py
"""

import io
import sys
from pathlib import Path

if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from strands import Agent
from common.config import get_model

# --- Step 1: Create an Agent that only drafts the email (does not send it) ---
drafter = Agent(
    model=get_model(),
    system_prompt="Draft a short, polite 3-sentence customer email offering a $25 credit for a delayed shipment.",
    callback_handler=None,
)

# --- Step 2: Generate the draft and show it to the human reviewer ---
draft = str(drafter("Customer: Alex Rivera, Order #7712 delayed by 3 days."))
print("--- DRAFT EMAIL ---\n")
print(draft)

# --- Step 3: Gate the final action on explicit human approval ---
choice = input("\nApprove sending this email? [y/n]: ").strip().lower()
if choice == "y":
    print("✅ Email sent!")
else:
    print("🛑 Cancelled — email was not sent.")

# ---------------------------------------------------------------
# Takeaways
#   - Separate AI drafting from high-stakes execution with a human approval gate.
# ---------------------------------------------------------------
