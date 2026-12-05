"""
9.2 Multi-Agent Relay
Module 9 · Strands Real-World Recipes | Read first: 09-strands-real-world-recipes/md/9_2_multi_agent.md

Problem: Turn messy meeting notes into a clean team update email using two Strands Agents in sequence.

Run (from the repo root):
  .venv\\Scripts\\python 09-strands-real-world-recipes\\code\\9_2_multi_agent.py
"""

import io
import sys
from pathlib import Path

if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from strands import Agent
from common.config import get_model

model = get_model()

# --- Step 1: Raw, unstructured meeting notes ---
messy_notes = """
ok so api latency spiked tuesday, sam thinks it's the redis pool, will check by thursday.
also marketing wants launch moved to nov 25, priya to confirm with legal.
oh and we approved the $400/mo staging db upgrade.
"""

# --- Step 2: Agent 1 extracts only structured Decisions & Action Items ---
extractor = Agent(
    model=model,
    system_prompt="Extract only Decisions and Action Items (with owner and due date if mentioned) as bullets.",
    callback_handler=None,
)

# --- Step 3: Agent 2 formats those bullets into a polished team email ---
email_writer = Agent(
    model=model,
    system_prompt="Turn the structured bullets into a crisp, friendly team update email with a Subject line.",
    callback_handler=None,
)

# --- Step 4: Pass Agent 1's output directly into Agent 2 ---
extracted = str(extractor(messy_notes))
email = email_writer(extracted)
print(email)

# ---------------------------------------------------------------
# Takeaways
#   - Chaining two simple Strands Agents in Python is easy to read and debug.
# ---------------------------------------------------------------
