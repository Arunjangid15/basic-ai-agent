# 🤖 Basic AI Agent

A minimal, from-scratch AI agent built with the Claude API — no frameworks,
just the core **reasoning + tool-use loop** that powers every real agent.

Built as a learning project to understand how AI agents actually work under
the hood, before reaching for frameworks like LangChain or LangGraph.

## What it does

Give the agent a task in plain language. It decides on its own whether it
needs a tool (calculator, clock, word counter) to answer, calls that tool,
and reasons over the result until it gives a final answer.

```
🧑 User: 15 ka square root nikaalo aur batao abhi kitna time hua hai

🔧 Tool call: calculator({'expression': 'math.sqrt(15)'})
   -> Result: 3.872983346207417

🔧 Tool call: get_current_time({})
   -> Result: 2026-08-08 14:32:01

✅ Final Answer: √15 ≈ 3.87, and the current time is 14:32.
```

## Setup

```bash
git clone https://github.com/<your-username>/basic-ai-agent.git
cd basic-ai-agent
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key-here"
python agent.py
```

## How it works

```
User task → sent to Claude
    ↓
Claude decides: "I need a tool" OR "I can answer directly"
    ↓
If tool needed:
    → run the Python function
    → send result back to Claude
    → repeat (Claude reasons again)
If direct answer:
    → print final answer, loop ends
```

This loop — **think → act → observe → repeat** — is the foundation of every
real-world agent, from customer support bots to coding agents. Frameworks
just add more tools, memory, and orchestration on top of this same idea.

## Project structure

| File | Purpose |
|---|---|
| `agent.py` | Core agent loop — talks to Claude, executes tools, loops until done |
| `tools.py` | Tool definitions: `calculator`, `get_current_time`, `word_counter` |
| `requirements.txt` | Python dependencies |

## Extending this

- Add a new tool (e.g. `weather(city)`) in `tools.py` + register its schema
- Add persistent memory across runs
- Add a real web search tool for internet access
- Chain multi-step tasks and watch the agent plan across tool calls

## License

MIT — free to use, modify, and learn from.
