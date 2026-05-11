# 30 Agents Toolkit — Claude Code Instructions

## Project Overview
31 production-ready AI agent architectures built from first principles.
Inspired by "30 Agents Every AI Engineer Must Build" (Packt, 2026) — original implementations, not copied code.

## Setup
```bash
uv sync
cp .env.example .env  # then fill in ANTHROPIC_API_KEY
```

## Running Tests
```bash
uv run pytest                        # all tests
uv run pytest tests/agents/ch05/     # single chapter
uv run pytest -k "test_planning"     # single agent
```

## Project Conventions
- Every agent inherits from `core/base_agent.py:BaseAgent`
- All LLM calls go through `core/llm_client.py:LLMClient` — never import anthropic/openai directly in agent files
- Agent inputs/outputs are Pydantic models defined in `core/types.py`
- Each agent file has a matching test in `tests/agents/`
- Tests must pass with `LLM_PROVIDER=mock` (no API key needed) via the MockLLM in `core/llm_client.py`

## Directory Map
```
core/           — shared infrastructure (base class, LLM client, memory, tools, types)
agents/         — 31 agent implementations, grouped by chapter
tests/          — pytest tests mirroring agents/ structure
examples/       — runnable end-to-end demos with Rich output
docs/plans/     — implementation plans
```

## Adding a New Agent
1. Create `agents/chXX_name/agent_name.py` inheriting `BaseAgent`
2. Add input/output Pydantic models to `core/types.py`
3. Write test in `tests/agents/chXX/test_agent_name.py`
4. Add example in `examples/`
