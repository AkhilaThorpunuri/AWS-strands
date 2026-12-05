# AWS Strands Agents

A beginner-friendly, hands-on course on **AWS Strands Agents** (`strands-agents`). You don't need any prior background in AI agents. Every topic has an **explanation page** (plain English + Mermaid diagrams) and a **runnable script** (one idea, fully commented, with sample output).

---

## How this course works

```mermaid
flowchart LR
    MD["📖 &lt;module&gt;/md/topic.md<br/>read: the idea, diagrams,<br/>sample output"] --> PY["💻 &lt;module&gt;/code/topic.py<br/>run: one self-contained<br/>script per topic"] --> TRY["🧪 'Try it yourself'<br/>change one thing,<br/>run again"]
```

- **Read** each module's `md/` pages, then **run** its matching scripts in `code/`.
- Every script is **self-contained**: it reads your model configuration from `settings.config` (Amazon Bedrock, OpenAI/NVIDIA, or local Ollama) and runs on its own.
- Every page has **🏠 Home · ⬅ Previous · Next ➡** links at the top and bottom.
- Start with **Module 0** to set up, then go in order. Each topic builds on the last.

```text
AWS-strands/
├── README.md                 ← you are here
├── example-settings.config   ← copy to settings.config (git-ignored)
├── requirements.txt          ← Python dependencies
├── common/                   ← optional shared config loader
├── 00-strands-setup/       ← one folder per module, with md/ and code/ inside
│   ├── md/
│   └── code/
├── 01-strands-agent-basics/
│   ├── md/
│   └── code/
└── ...
```

## Learning path

```mermaid
flowchart LR
    M0["0️⃣ Getting<br/>Started"] --> M1["1️⃣ Agent<br/>Fundamentals"] --> M2["2️⃣ Model<br/>Providers"] --> M3["3️⃣ Tools<br/>& MCP"] --> M4["4️⃣ Structured<br/>& Streaming"]
    M4 --> M5["5️⃣ State &<br/>Sessions"] --> M6["6️⃣ Hooks &<br/>Guardrails"] --> M7["7️⃣ Multi-Agent<br/>Patterns"] --> M8["8️⃣ Production<br/>on AWS"] --> M9["9️⃣ Real-World<br/>Recipes"]
    M3 -.->|"short on time? jump to"| M9
```

> **In a hurry?** After Module 3, try **[Module 9: Simple Patterns](#module-9-strands-real-world-recipes-problems--solutions)**: five tiny problem → solution examples (single agent, multi-agent relay, parallel fan-out, human-in-the-loop, guardrails).

---

## Table of Contents

### Module 0: Getting Started

| # | Topic | Code | You'll learn |
|---|---|---|---|
| 0.1 | [Setup & Model Keys](00-strands-setup/md/0_1_setup_and_keys.md) | [0_1_check_setup.py](00-strands-setup/code/0_1_check_setup.py) | Install `strands-agents`, configure `settings.config`, verify everything works |
| 0.2 | [Words You Need to Know](00-strands-setup/md/0_2_words_you_need_to_know.md) | [0_2_glossary_in_code.py](00-strands-setup/code/0_2_glossary_in_code.py) | The 10 core concepts Strands uses everywhere, in real code |

### Module 1: Agent Fundamentals

| # | Topic | Code | You'll learn |
|---|---|---|---|
| 1.1 | [LLM vs Agent](01-strands-agent-basics/md/1_1_llm_vs_agent.md) | [1_1_llm_vs_agent.py](01-strands-agent-basics/code/1_1_llm_vs_agent.py) | Why an agent with tools beats a plain LLM call |
| 1.2 | [The Model-Driven Agent Loop](01-strands-agent-basics/md/1_2_agent_loop.md) | [1_2_agent_loop.py](01-strands-agent-basics/code/1_2_agent_loop.py) | Think → tool call → observe → respond, and how Strands runs it automatically |
| 1.3 | [System Prompts & Personas](01-strands-agent-basics/md/1_3_system_prompts.md) | [1_3_system_prompts.py](01-strands-agent-basics/code/1_3_system_prompts.py) | Steering tone, constraints, and behavior with `system_prompt` |

### Module 2: Model Providers

| # | Topic | Code | You'll learn |
|---|---|---|---|
| 2.1 | [Amazon Bedrock](02-strands-models-bedrock-and-providers/md/2_1_bedrock_model.md) | [2_1_bedrock_model.py](02-strands-models-bedrock-and-providers/code/2_1_bedrock_model.py) | `BedrockModel`, inference profiles, region, temperature, and streaming |
| 2.2 | [OpenAI, NVIDIA & Custom Endpoints](02-strands-models-bedrock-and-providers/md/2_2_openai_and_nvidia.md) | [2_2_openai_and_nvidia.py](02-strands-models-bedrock-and-providers/code/2_2_openai_and_nvidia.py) | `OpenAIModel` with `client_args` for OpenAI or any OpenAI-compatible API |
| 2.3 | [Local Models with Ollama](02-strands-models-bedrock-and-providers/md/2_3_ollama_local.md) | [2_3_ollama_local.py](02-strands-models-bedrock-and-providers/code/2_3_ollama_local.py) | `OllamaModel` for zero-cost local inference on your own machine |

### Module 3: Tools & MCP

| # | Topic | Code | You'll learn |
|---|---|---|---|
| 3.1 | [Built-in Tools](03-strands-tools-and-mcp/md/3_1_builtin_tools.md) | [3_1_builtin_tools.py](03-strands-tools-and-mcp/code/3_1_builtin_tools.py) | Ready-made tools from `strands_tools` (`calculator`, `current_time`, `file_read`) |
| 3.2 | [Custom `@tool` Functions](03-strands-tools-and-mcp/md/3_2_custom_tools.md) | [3_2_custom_tools.py](03-strands-tools-and-mcp/code/3_2_custom_tools.py) | Turning any Python function into a tool with type hints and docstrings |
| 3.3 | [Model Context Protocol (MCP)](03-strands-tools-and-mcp/md/3_3_mcp_tools.md) | [3_3_mcp_tools.py](03-strands-tools-and-mcp/code/3_3_mcp_tools.py) | Connecting external MCP tool servers via `MCPClient` |

### Module 4: Structured Outputs & Streaming

| # | Topic | Code | You'll learn |
|---|---|---|---|
| 4.1 | [Structured Output with Pydantic](04-strands-structured-output-and-streaming/md/4_1_structured_output.md) | [4_1_structured_output.py](04-strands-structured-output-and-streaming/code/4_1_structured_output.py) | Guaranteed typed schemas with `structured_output_model` |
| 4.2 | [Streaming & Async Execution](04-strands-structured-output-and-streaming/md/4_2_streaming_and_async.md) | [4_2_streaming_and_async.py](04-strands-structured-output-and-streaming/code/4_2_streaming_and_async.py) | Token-by-token streaming with `stream_async` and callback handlers |

### Module 5: State, Sessions & Memory

| # | Topic | Code | You'll learn |
|---|---|---|---|
| 5.1 | [Conversation Management](05-strands-sessions-and-memory/md/5_1_conversation_management.md) | [5_1_conversation_management.py](05-strands-sessions-and-memory/code/5_1_conversation_management.py) | Multi-turn context, `agent.messages`, and `SlidingWindowConversationManager` |
| 5.2 | [Persistent Sessions](05-strands-sessions-and-memory/md/5_2_session_managers.md) | [5_2_session_managers.py](05-strands-sessions-and-memory/code/5_2_session_managers.py) | Saving and resuming conversations with `FileSessionManager` and `S3SessionManager` |

### Module 6: Hooks, Guardrails & Observability

| # | Topic | Code | You'll learn |
|---|---|---|---|
| 6.1 | [Lifecycle Hooks](06-strands-hooks-and-bedrock-guardrails/md/6_1_hooks.md) | [6_1_hooks.py](06-strands-hooks-and-bedrock-guardrails/code/6_1_hooks.py) | Intercepting tool calls and model events with `HookProvider` |
| 6.2 | [Bedrock Guardrails & Safety](06-strands-hooks-and-bedrock-guardrails/md/6_2_guardrails.md) | [6_2_guardrails.py](06-strands-hooks-and-bedrock-guardrails/code/6_2_guardrails.py) | Enforcing content policies with Amazon Bedrock Guardrails and custom checks |

### Module 7: Multi-Agent Patterns

| # | Topic | Code | You'll learn |
|---|---|---|---|
| 7.1 | [Agents as Tools](07-strands-multi-agent-swarm-and-graph/md/7_1_agents_as_tools.md) | [7_1_agents_as_tools.py](07-strands-multi-agent-swarm-and-graph/code/7_1_agents_as_tools.py) | Manager-to-specialist delegation using `.as_tool()` |
| 7.2 | [Swarm (Autonomous Handoffs)](07-strands-multi-agent-swarm-and-graph/md/7_2_swarm.md) | [7_2_swarm.py](07-strands-multi-agent-swarm-and-graph/code/7_2_swarm.py) | Peer-to-peer collaboration where agents hand off work dynamically |
| 7.3 | [Graph Workflows](07-strands-multi-agent-swarm-and-graph/md/7_3_graph_workflows.md) | [7_3_graph_workflows.py](07-strands-multi-agent-swarm-and-graph/code/7_3_graph_workflows.py) | Deterministic DAGs and conditional routing with `GraphBuilder` |

### Module 8: Production & AWS Deployment

| # | Topic | Code | You'll learn |
|---|---|---|---|
| 8.1 | [AWS Lambda & API Gateway](08-strands-aws-deployment/md/8_1_aws_lambda_deployment.md) | [8_1_lambda_handler.py](08-strands-aws-deployment/code/8_1_lambda_handler.py) | Running a Strands agent inside a serverless AWS Lambda handler |
| 8.2 | [Containers & FastAPI Serving](08-strands-aws-deployment/md/8_2_agentcore_and_containers.md) | [8_2_fastapi_server.py](08-strands-aws-deployment/code/8_2_fastapi_server.py) | Exposing Strands over HTTP/SSE for containers, ECS, or Bedrock AgentCore |

### Module 9: Strands Real-World Recipes (problems & solutions)

Small, everyday problems, each solved with one pattern. Short scripts, no extras.

| # | Pattern | Code | The problem it solves |
|---|---|---|---|
| 9.1 | [Single Agent](09-strands-real-world-recipes/md/9_1_single_agent.md) | [9_1_single_agent.py](09-strands-real-world-recipes/code/9_1_single_agent.py) | Reply politely to an angry customer review |
| 9.2 | [Multi-Agent Relay](09-strands-real-world-recipes/md/9_2_multi_agent.md) | [9_2_multi_agent.py](09-strands-real-world-recipes/code/9_2_multi_agent.py) | Turn messy meeting notes into a clean team email |
| 9.3 | [Parallel Agents](09-strands-real-world-recipes/md/9_3_parallel_agents.md) | [9_3_parallel_agents.py](09-strands-real-world-recipes/code/9_3_parallel_agents.py) | Get 3 expert opinions at once, then a go / no-go |
| 9.4 | [Human in the Loop (HITL)](09-strands-real-world-recipes/md/9_4_human_in_the_loop.md) | [9_4_human_in_the_loop.py](09-strands-real-world-recipes/code/9_4_human_in_the_loop.py) | Don't send a customer email until a person approves it |
| 9.5 | [Guardrails](09-strands-real-world-recipes/md/9_5_guardrails.md) | [9_5_guardrails.py](09-strands-real-world-recipes/code/9_5_guardrails.py) | Make sure a product description is short and shows the price |

```mermaid
flowchart LR
    Q{"What does<br/>your job need?"} -->|"one skill"| P1["9.1 Single agent"]
    Q -->|"several skills, in order"| P2["9.2 Multi-agent relay"]
    Q -->|"independent opinions"| P3["9.3 Parallel agents"]
    Q -->|"a person must approve"| P4["9.4 Human in the loop"]
    Q -->|"rules code can check"| P5["9.5 Guardrails"]
```

---

## Quick start

```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
```

Copy `example-settings.config` to `settings.config` in the repo root and configure one provider (Amazon Bedrock, NVIDIA NIM, OpenAI, or Ollama):

```text
AWS_REGION='us-east-1'
BEDROCK_MODEL_ID='us.amazon.nova-pro-v1:0'
```

Then run the setup check:

```powershell
.venv\Scripts\python 00-strands-setup\code\0_1_check_setup.py
```

Full details: [0.1 Setup & Model Keys](00-strands-setup/md/0_1_setup_and_keys.md).

