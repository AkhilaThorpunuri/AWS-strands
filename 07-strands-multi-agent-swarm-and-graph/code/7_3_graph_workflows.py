"""
7.3 Graph Workflows
Module 7 · Strands Multi-Agent Swarm & Graph | Read first: 07-strands-multi-agent-swarm-and-graph/md/7_3_graph_workflows.md

What you'll learn:
  - How to wire Strands Agents into a fixed, predictable pipeline with GraphBuilder.

Run (from the repo root):
  .venv\\Scripts\\python 07-strands-multi-agent-swarm-and-graph\\code\\7_3_graph_workflows.py
"""

import io
import sys
from pathlib import Path

if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from strands import Agent
from strands.multiagent import GraphBuilder
from common.config import get_model

# --- Step 1: Load the model ---
model = get_model()

# --- Step 2: Create 3 focused Agents for each stage of the pipeline ---
# Setting `callback_handler=None` keeps intermediate agent output quiet until the end.
researcher = Agent(
    model=model,
    system_prompt="List 3 key technical facts about the given topic in bullet points.",
    callback_handler=None,
)
analyst = Agent(
    model=model,
    system_prompt="Identify the top 2 business benefits from the research provided.",
    callback_handler=None,
)
writer = Agent(
    model=model,
    system_prompt="Write a crisp 3-sentence executive summary combining the facts and benefits.",
    callback_handler=None,
)

# --- Step 3: Build the deterministic Graph (researcher -> analyst -> writer) ---
builder = GraphBuilder()
builder.add_node(researcher, "researcher")
builder.add_node(analyst, "analyst")
builder.add_node(writer, "writer")
builder.add_edge("researcher", "analyst")  # output of researcher feeds into analyst
builder.add_edge("analyst", "writer")      # output of analyst feeds into writer
builder.set_entry_point("researcher")      # where execution starts

graph = builder.build()

# --- Step 4: Run the Graph on a topic ---
result = graph("Serverless AI agents on AWS Lambda")

# --- Step 5: Print execution order and the final node's output ---
order = [node.node_id for node in result.execution_order]
print(f"Graph status: {result.status}")
print(f"Execution order: {order}")
print(f"\nFinal report:\n{result.results['writer'].result}")

# ---------------------------------------------------------------
# Takeaways
#   - GraphBuilder enforces deterministic node-to-node execution order.
# ---------------------------------------------------------------
