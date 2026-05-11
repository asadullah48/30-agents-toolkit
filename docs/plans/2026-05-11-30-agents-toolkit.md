# 30 Agents Toolkit Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build 31 production-ready AI agent architectures from first principles, all running end-to-end.

**Architecture:** Each agent inherits a shared `BaseAgent` abstract class and routes all LLM calls through a unified `LLMClient` that supports Anthropic, OpenAI, and a MockLLM (no API key needed for tests). Agents are grouped by chapter, each with its own module, Pydantic I/O types, and pytest test.

**Tech Stack:** Python 3.12+, UV, Anthropic Claude SDK, Pydantic v2, ChromaDB, Rich, pytest + pytest-asyncio

---

## Phase 1: Core Infrastructure (Do This First — Everything Depends On It)

---

### Task 1: Shared Type Definitions

**Files:**
- Create: `core/types.py`
- Test: `tests/core/test_types.py`

**Step 1: Write the failing test**
```python
# tests/core/test_types.py
from core.types import AgentInput, AgentOutput, Message, Role

def test_agent_input_requires_task():
    inp = AgentInput(task="summarize this doc")
    assert inp.task == "summarize this doc"
    assert inp.context == {}

def test_agent_output_has_result_and_metadata():
    out = AgentOutput(result="done", agent_name="TestAgent")
    assert out.result == "done"
    assert out.success is True

def test_message_role_enum():
    msg = Message(role=Role.USER, content="hello")
    assert msg.role == Role.USER
```

**Step 2: Run to verify it fails**
```
uv run pytest tests/core/test_types.py -v
```
Expected: `ModuleNotFoundError: No module named 'core'`

**Step 3: Write minimal implementation**
```python
# core/types.py
from enum import Enum
from typing import Any
from pydantic import BaseModel, Field

class Role(str, Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"

class Message(BaseModel):
    role: Role
    content: str

class AgentInput(BaseModel):
    task: str
    context: dict[str, Any] = Field(default_factory=dict)
    messages: list[Message] = Field(default_factory=list)

class AgentOutput(BaseModel):
    result: str
    success: bool = True
    agent_name: str
    metadata: dict[str, Any] = Field(default_factory=dict)
    error: str | None = None

class ToolCall(BaseModel):
    name: str
    arguments: dict[str, Any]

class ToolResult(BaseModel):
    tool_name: str
    result: Any
    success: bool = True
    error: str | None = None
```

**Step 4: Add `__init__.py` files**
```
core/__init__.py
tests/__init__.py
tests/core/__init__.py
tests/agents/__init__.py
```

**Step 5: Run to verify it passes**
```
uv run pytest tests/core/test_types.py -v
```
Expected: 3 PASSED

**Step 6: Commit**
```bash
git add core/ tests/
git commit -m "feat: add shared Pydantic types (AgentInput, AgentOutput, Message, Role)"
```

---

### Task 2: LLM Client with Mock Support

**Files:**
- Create: `core/llm_client.py`
- Test: `tests/core/test_llm_client.py`

**Step 1: Write the failing test**
```python
# tests/core/test_llm_client.py
from core.llm_client import LLMClient

def test_mock_llm_returns_configured_response():
    client = LLMClient(provider="mock")
    response = client.complete([{"role": "user", "content": "hello"}])
    assert isinstance(response, str)
    assert len(response) > 0

def test_mock_llm_custom_response():
    client = LLMClient(provider="mock", mock_response="pong")
    response = client.complete([{"role": "user", "content": "ping"}])
    assert response == "pong"

def test_llm_client_defaults_to_env_provider(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "mock")
    client = LLMClient()
    assert client.provider == "mock"
```

**Step 2: Run to verify it fails**
```
uv run pytest tests/core/test_llm_client.py -v
```

**Step 3: Write minimal implementation**
```python
# core/llm_client.py
import os
from typing import Any
from dotenv import load_dotenv

load_dotenv()

class MockLLM:
    def __init__(self, response: str = "Mock LLM response."):
        self._response = response

    def complete(self, messages: list[dict], **kwargs) -> str:
        return self._response

class LLMClient:
    def __init__(self, provider: str | None = None, mock_response: str = "Mock LLM response.", model: str | None = None):
        self.provider = provider or os.getenv("LLM_PROVIDER", "anthropic")
        self.model = model or os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6")
        self._mock_response = mock_response
        self._client = self._build_client()

    def _build_client(self):
        if self.provider == "mock":
            return MockLLM(self._mock_response)
        if self.provider == "anthropic":
            import anthropic
            return anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        if self.provider == "openai":
            import openai
            return openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        raise ValueError(f"Unknown provider: {self.provider}")

    def complete(self, messages: list[dict[str, Any]], system: str = "", max_tokens: int = 2048, **kwargs) -> str:
        if self.provider == "mock":
            return self._client.complete(messages)
        if self.provider == "anthropic":
            resp = self._client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                system=system,
                messages=messages,
                **kwargs,
            )
            return resp.content[0].text
        if self.provider == "openai":
            all_messages = ([{"role": "system", "content": system}] if system else []) + messages
            resp = self._client.chat.completions.create(
                model="gpt-4o", messages=all_messages, max_tokens=max_tokens, **kwargs
            )
            return resp.choices[0].message.content
```

**Step 4: Run to verify it passes**
```
uv run pytest tests/core/test_llm_client.py -v
```
Expected: 3 PASSED

**Step 5: Commit**
```bash
git add core/llm_client.py tests/core/test_llm_client.py
git commit -m "feat: add LLMClient with Mock/Anthropic/OpenAI support"
```

---

### Task 3: BaseAgent Abstract Class

**Files:**
- Create: `core/base_agent.py`
- Test: `tests/core/test_base_agent.py`

**Step 1: Write the failing test**
```python
# tests/core/test_base_agent.py
import pytest
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput
from core.llm_client import LLMClient

class EchoAgent(BaseAgent):
    name = "EchoAgent"
    description = "Echoes the task back"

    def run(self, inp: AgentInput) -> AgentOutput:
        return AgentOutput(result=f"Echo: {inp.task}", agent_name=self.name)

def test_base_agent_subclass_runs():
    agent = EchoAgent(llm=LLMClient(provider="mock"))
    result = agent.run(AgentInput(task="hello"))
    assert result.result == "Echo: hello"
    assert result.agent_name == "EchoAgent"

def test_base_agent_cannot_be_instantiated_directly():
    with pytest.raises(TypeError):
        BaseAgent(llm=LLMClient(provider="mock"))

def test_base_agent_has_llm_client():
    agent = EchoAgent(llm=LLMClient(provider="mock"))
    assert agent.llm is not None
```

**Step 2: Run to verify it fails**
```
uv run pytest tests/core/test_base_agent.py -v
```

**Step 3: Write minimal implementation**
```python
# core/base_agent.py
from abc import ABC, abstractmethod
from core.types import AgentInput, AgentOutput
from core.llm_client import LLMClient

class BaseAgent(ABC):
    name: str = "BaseAgent"
    description: str = ""

    def __init__(self, llm: LLMClient | None = None):
        self.llm = llm or LLMClient()

    @abstractmethod
    def run(self, inp: AgentInput) -> AgentOutput:
        """Execute the agent and return a structured result."""

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(provider={self.llm.provider})"
```

**Step 4: Run to verify it passes**
```
uv run pytest tests/core/ -v
```
Expected: All PASSED

**Step 5: Commit**
```bash
git add core/base_agent.py tests/core/test_base_agent.py
git commit -m "feat: add BaseAgent abstract class"
```

---

### Task 4: Memory Module

**Files:**
- Create: `core/memory.py`
- Test: `tests/core/test_memory.py`

**Step 1: Write the failing test**
```python
# tests/core/test_memory.py
from core.memory import ShortTermMemory, LongTermMemory
from core.types import Message, Role

def test_short_term_stores_and_retrieves():
    mem = ShortTermMemory(max_messages=3)
    mem.add(Message(role=Role.USER, content="hello"))
    mem.add(Message(role=Role.ASSISTANT, content="hi"))
    assert len(mem.get_all()) == 2

def test_short_term_respects_max():
    mem = ShortTermMemory(max_messages=2)
    for i in range(5):
        mem.add(Message(role=Role.USER, content=f"msg {i}"))
    assert len(mem.get_all()) == 2

def test_short_term_clear():
    mem = ShortTermMemory()
    mem.add(Message(role=Role.USER, content="test"))
    mem.clear()
    assert len(mem.get_all()) == 0

def test_long_term_stores_and_searches():
    mem = LongTermMemory(collection_name="test_col", persist_dir=":memory:")
    mem.store("Python is great for AI", metadata={"topic": "python"})
    results = mem.search("AI programming language", n_results=1)
    assert len(results) >= 1
```

**Step 2: Run to verify it fails**
```
uv run pytest tests/core/test_memory.py -v
```

**Step 3: Write minimal implementation**
```python
# core/memory.py
from collections import deque
from core.types import Message
import chromadb

class ShortTermMemory:
    def __init__(self, max_messages: int = 100):
        self._messages: deque[Message] = deque(maxlen=max_messages)

    def add(self, message: Message) -> None:
        self._messages.append(message)

    def get_all(self) -> list[Message]:
        return list(self._messages)

    def to_dicts(self) -> list[dict]:
        return [{"role": m.role.value, "content": m.content} for m in self._messages]

    def clear(self) -> None:
        self._messages.clear()

class LongTermMemory:
    def __init__(self, collection_name: str = "agent_memory", persist_dir: str = ".chroma"):
        if persist_dir == ":memory:":
            self._client = chromadb.EphemeralClient()
        else:
            self._client = chromadb.PersistentClient(path=persist_dir)
        self._collection = self._client.get_or_create_collection(collection_name)
        self._counter = 0

    def store(self, text: str, metadata: dict | None = None) -> None:
        self._counter += 1
        self._collection.add(
            documents=[text],
            ids=[f"doc_{self._counter}"],
            metadatas=[metadata or {}],
        )

    def search(self, query: str, n_results: int = 5) -> list[dict]:
        results = self._collection.query(query_texts=[query], n_results=n_results)
        return [
            {"text": doc, "metadata": meta}
            for doc, meta in zip(results["documents"][0], results["metadatas"][0])
        ]
```

**Step 4: Run to verify it passes**
```
uv run pytest tests/core/ -v
```

**Step 5: Commit**
```bash
git add core/memory.py tests/core/test_memory.py
git commit -m "feat: add ShortTermMemory (deque) and LongTermMemory (ChromaDB)"
```

---

### Task 5: Tool Registry

**Files:**
- Create: `core/tools.py`
- Test: `tests/core/test_tools.py`

**Step 1: Write the failing test**
```python
# tests/core/test_tools.py
from core.tools import ToolRegistry

def test_register_and_call_tool():
    registry = ToolRegistry()

    @registry.register
    def add(a: int, b: int) -> int:
        """Adds two numbers."""
        return a + b

    result = registry.call("add", {"a": 2, "b": 3})
    assert result.result == 5
    assert result.success is True

def test_unknown_tool_returns_error():
    registry = ToolRegistry()
    result = registry.call("nonexistent", {})
    assert result.success is False
    assert "not found" in result.error.lower()

def test_registry_lists_tools():
    registry = ToolRegistry()

    @registry.register
    def greet(name: str) -> str:
        """Says hello."""
        return f"Hello {name}"

    tools = registry.list_tools()
    assert any(t["name"] == "greet" for t in tools)
```

**Step 2: Run to verify it fails**
```
uv run pytest tests/core/test_tools.py -v
```

**Step 3: Write minimal implementation**
```python
# core/tools.py
from typing import Callable, Any
from core.types import ToolResult

class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, Callable] = {}

    def register(self, fn: Callable) -> Callable:
        self._tools[fn.__name__] = fn
        return fn

    def call(self, name: str, arguments: dict[str, Any]) -> ToolResult:
        if name not in self._tools:
            return ToolResult(tool_name=name, result=None, success=False, error=f"Tool '{name}' not found")
        try:
            result = self._tools[name](**arguments)
            return ToolResult(tool_name=name, result=result, success=True)
        except Exception as e:
            return ToolResult(tool_name=name, result=None, success=False, error=str(e))

    def list_tools(self) -> list[dict]:
        return [
            {"name": name, "description": (fn.__doc__ or "").strip()}
            for name, fn in self._tools.items()
        ]
```

**Step 4: Run all core tests**
```
uv run pytest tests/core/ -v
```
Expected: All PASSED

**Step 5: Commit**
```bash
git add core/tools.py tests/core/test_tools.py
git commit -m "feat: add ToolRegistry with register/call/list"
```

---

## Phase 2: Foundation Agents — Chapters 5–8 (12 agents)

---

### Task 6: AutonomousDecisionAgent (Ch05 #1)

**Files:**
- Create: `agents/ch05_foundations/autonomous_decision.py`
- Test: `tests/agents/ch05/test_autonomous_decision.py`

**Step 1: Write the failing test**
```python
from agents.ch05_foundations.autonomous_decision import AutonomousDecisionAgent
from core.types import AgentInput
from core.llm_client import LLMClient

def test_agent_returns_decision():
    agent = AutonomousDecisionAgent(llm=LLMClient(provider="mock", mock_response="Decision: Option A"))
    result = agent.run(AgentInput(task="Should I use REST or GraphQL?"))
    assert result.success is True
    assert result.agent_name == "AutonomousDecisionAgent"

def test_agent_includes_reasoning_in_metadata():
    agent = AutonomousDecisionAgent(llm=LLMClient(provider="mock", mock_response="I choose B because X"))
    result = agent.run(AgentInput(task="Pick a database"))
    assert "reasoning" in result.metadata
```

**Step 2: Add `__init__.py` files needed**
```
agents/__init__.py
agents/ch05_foundations/__init__.py
tests/agents/__init__.py
tests/agents/ch05/__init__.py
```

**Step 3: Write implementation**
```python
# agents/ch05_foundations/autonomous_decision.py
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are an autonomous decision-making agent.
Evaluate options, reason through trade-offs, and commit to a clear decision.
Structure: DECISION: <choice> / REASONING: <why> / CONFIDENCE: <high|medium|low>"""

class AutonomousDecisionAgent(BaseAgent):
    name = "AutonomousDecisionAgent"
    description = "Makes autonomous decisions by evaluating options and trade-offs"

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": inp.task}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"reasoning": response, "task": inp.task},
        )
```

**Step 4: Run to verify it passes**
```
uv run pytest tests/agents/ch05/test_autonomous_decision.py -v
```

**Step 5: Commit**
```bash
git add agents/ch05_foundations/ tests/agents/ch05/
git commit -m "feat(ch05): add AutonomousDecisionAgent"
```

---

### Task 7: PlanningAgent (Ch05 #2)

```python
# agents/ch05_foundations/planning_agent.py
import re
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a planning agent. Break complex goals into ordered, actionable steps.
Format each step as: Step N: <action>"""

class PlanningAgent(BaseAgent):
    name = "PlanningAgent"
    description = "Decomposes complex goals into ordered, actionable step plans"

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Create a plan for: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        steps = re.findall(r"Step\s+\d+:?\s+(.+)", response)
        return AgentOutput(result=response, agent_name=self.name,
                           metadata={"steps": steps, "step_count": len(steps)})
```

**Test:** verify `result.metadata["steps"]` is a list
**Commit:** `feat(ch05): add PlanningAgent with step extraction`

---

### Task 8: MemoryAugmentedAgent (Ch05 #3)

```python
# agents/ch05_foundations/memory_augmented.py
from core.base_agent import BaseAgent
from core.memory import ShortTermMemory
from core.types import AgentInput, AgentOutput, Message, Role

class MemoryAugmentedAgent(BaseAgent):
    name = "MemoryAugmentedAgent"
    description = "Maintains conversation history across multiple turns"

    def __init__(self, llm=None, max_memory: int = 50):
        super().__init__(llm)
        self.memory = ShortTermMemory(max_messages=max_memory)

    def run(self, inp: AgentInput) -> AgentOutput:
        self.memory.add(Message(role=Role.USER, content=inp.task))
        response = self.llm.complete(messages=self.memory.to_dicts())
        self.memory.add(Message(role=Role.ASSISTANT, content=response))
        return AgentOutput(result=response, agent_name=self.name,
                           metadata={"memory_length": len(self.memory.get_all())})

    def clear_memory(self) -> None:
        self.memory.clear()
```

**Test:** call agent twice, assert `len(memory.get_all()) >= 2`
**Commit:** `feat(ch05): add MemoryAugmentedAgent`

---

### Task 9: KnowledgeRetrievalAgent (Ch06 #1 — RAG)

```python
# agents/ch06_knowledge/knowledge_retrieval.py
from core.base_agent import BaseAgent
from core.memory import LongTermMemory
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a knowledge retrieval agent. Answer using the provided context.
If context doesn't contain the answer, say so clearly."""

class KnowledgeRetrievalAgent(BaseAgent):
    name = "KnowledgeRetrievalAgent"
    description = "Answers questions using a ChromaDB vector store (RAG)"

    def __init__(self, llm=None, persist_dir: str = ".chroma"):
        super().__init__(llm)
        self.kb = LongTermMemory(collection_name="knowledge", persist_dir=persist_dir)

    def ingest(self, text: str, metadata: dict | None = None) -> None:
        self.kb.store(text, metadata)

    def run(self, inp: AgentInput) -> AgentOutput:
        docs = self.kb.search(inp.task, n_results=3)
        context = "\n".join(d["text"] for d in docs) if docs else "No relevant context found."
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Context:\n{context}\n\nQuestion: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(result=response, agent_name=self.name,
                           metadata={"retrieved_docs": docs, "doc_count": len(docs)})
```

**Commit:** `feat(ch06): add KnowledgeRetrievalAgent (advanced RAG)`

---

### Tasks 10–17: Remaining Ch06–Ch08 Agents

Follow identical TDD pattern. Full implementation stubs:

| Task | Agent | Key Pattern |
|------|-------|-------------|
| 10 | DocumentIntelligenceAgent | reads `inp.context["document"]`, calls `analyze_file(path)` |
| 11 | ScientificResearchAgent | structures output as hypothesis/method/conclusion |
| 12 | ToolUsingAgent | parses JSON tool calls from LLM response |
| 13 | ChainOrchestrator | runs list of agents sequentially, passes output as next input |
| 14 | AgenticWorkflowSystem | DAG of agents with conditional branching |
| 15 | DataAnalysisAgent | accepts CSV/JSON in context, returns stats + insights |
| 16 | VerificationAgent | runs a claim through multiple checks, returns pass/fail |
| 17 | GeneralProblemSolver | ReAct loop: Think → Act → Observe → repeat |

---

## Phase 3: Application Agents — Chapters 9–12 (11 agents)

| Task | Agent | Key Pattern | Commit |
|------|-------|-------------|--------|
| 18 | CodeGenerationAgent | extracts code block from response | `feat(ch09)` |
| 19 | SecurityHardenedAgent | input sanitization + prompt injection defense | `feat(ch09)` |
| 20 | SelfImprovingAgent | critiques its own output then revises | `feat(ch09)` |
| 21 | ConversationalAgent | ShortTermMemory + persona system prompt | `feat(ch10)` |
| 22 | ContentCreationAgent | tone/format/length control via context | `feat(ch10)` |
| 23 | RecommendationAgent | LongTermMemory of user preferences | `feat(ch10)` |
| 24 | VisionLanguageAgent | base64 image in context → Claude vision | `feat(ch11)` |
| 25 | AudioProcessingAgent | transcript in context → analysis | `feat(ch11)` |
| 26 | PhysicalSensingAgent | sensor data dict → anomaly detection | `feat(ch11)` |
| 27 | EthicalReasoningAgent | multi-framework ethics check (utilitarian/deontological) | `feat(ch12)` |
| 28 | ExplainableAgent | returns decision + step-by-step explanation | `feat(ch12)` |

---

## Phase 4: Domain-Specific Agents — Chapters 13–16 (8 agents)

| Task | Agent | Domain | Commit |
|------|-------|--------|--------|
| 29 | HealthcareIntelligenceAgent | clinical decision support, always defers final decisions to clinicians | `feat(ch13)` |
| 30 | ScientificDiscoveryAgent | hypothesis generation from data patterns | `feat(ch13)` |
| 31 | FinancialAdvisoryAgent | portfolio analysis, compliance-aware | `feat(ch14)` |
| 32 | LegalIntelligenceAgent | case research with citation tracking | `feat(ch14)` |
| 33 | EducationIntelligenceAgent | adaptive Socratic teaching, tracks learner level | `feat(ch15)` |
| 34 | CollectiveIntelligenceAgent | multi-agent debate → consensus | `feat(ch15)` |
| 35 | EmbodiedIntelligenceAgent | perceive-plan-act loop with state tracking | `feat(ch16)` |
| 36 | DomainTransformingAgent | cross-domain knowledge transfer | `feat(ch16)` |

---

## Phase 5: Examples & Final Validation

### Task 37: End-to-End Example Runner

**File:** `examples/run_all.py`

```python
# examples/run_all.py
"""Run all 31 agents with a single task and print a results table."""
from rich.console import Console
from rich.table import Table
from core.llm_client import LLMClient
from core.types import AgentInput

def run_all_agents():
    from agents.ch05_foundations.autonomous_decision import AutonomousDecisionAgent
    from agents.ch05_foundations.planning_agent import PlanningAgent
    from agents.ch05_foundations.memory_augmented import MemoryAugmentedAgent
    # ... import remaining agents

    llm = LLMClient()
    agents_list = [
        AutonomousDecisionAgent(llm=llm),
        PlanningAgent(llm=llm),
        MemoryAugmentedAgent(llm=llm),
        # ... all 31
    ]

    console = Console()
    table = Table(title="30 Agents Toolkit — All Agents End-to-End")
    table.add_column("Agent", style="cyan")
    table.add_column("Status", style="green")
    table.add_column("Result Preview")

    for agent in agents_list:
        try:
            result = agent.run(AgentInput(task="Demonstrate your capability in one sentence."))
            status = "[green]PASS[/green]" if result.success else "[red]FAIL[/red]"
            table.add_row(agent.name, status, result.result[:60] + "...")
        except Exception as e:
            table.add_row(agent.name, "[red]ERROR[/red]", str(e)[:60])

    console.print(table)

if __name__ == "__main__":
    run_all_agents()
```

**Run full test suite:**
```bash
uv run pytest --cov=agents --cov=core --cov-report=term-missing -v
```
Expected: 31+ tests, all PASSED, coverage >80%

**Final commit:**
```bash
git add examples/
git commit -m "feat: add end-to-end example runner for all 31 agents"
```

---

## One-Time Setup

```bash
pip install uv
cd D:\30-agents-toolkit
uv sync --extra dev
cp .env.example .env
# Set ANTHROPIC_API_KEY in .env

# Run tests (no API key — mock mode)
set LLM_PROVIDER=mock && uv run pytest -v

# Run with real Claude
uv run pytest -v

# Run all agents end-to-end
uv run python examples/run_all.py
```

---

## Agent Inventory — 31 Total

| # | Agent | Module | Status |
|---|-------|--------|--------|
| 1 | AutonomousDecisionAgent | ch05_foundations | ☐ |
| 2 | PlanningAgent | ch05_foundations | ☐ |
| 3 | MemoryAugmentedAgent | ch05_foundations | ☐ |
| 4 | KnowledgeRetrievalAgent | ch06_knowledge | ☐ |
| 5 | DocumentIntelligenceAgent | ch06_knowledge | ☐ |
| 6 | ScientificResearchAgent | ch06_knowledge | ☐ |
| 7 | ToolUsingAgent | ch07_orchestration | ☐ |
| 8 | ChainOrchestrator | ch07_orchestration | ☐ |
| 9 | AgenticWorkflowSystem | ch07_orchestration | ☐ |
| 10 | DataAnalysisAgent | ch08_reasoning | ☐ |
| 11 | VerificationAgent | ch08_reasoning | ☐ |
| 12 | GeneralProblemSolver | ch08_reasoning | ☐ |
| 13 | CodeGenerationAgent | ch09_software_dev | ☐ |
| 14 | SecurityHardenedAgent | ch09_software_dev | ☐ |
| 15 | SelfImprovingAgent | ch09_software_dev | ☐ |
| 16 | ConversationalAgent | ch10_conversational | ☐ |
| 17 | ContentCreationAgent | ch10_conversational | ☐ |
| 18 | RecommendationAgent | ch10_conversational | ☐ |
| 19 | VisionLanguageAgent | ch11_multimodal | ☐ |
| 20 | AudioProcessingAgent | ch11_multimodal | ☐ |
| 21 | PhysicalSensingAgent | ch11_multimodal | ☐ |
| 22 | EthicalReasoningAgent | ch12_ethical | ☐ |
| 23 | ExplainableAgent | ch12_ethical | ☐ |
| 24 | HealthcareIntelligenceAgent | ch13_healthcare | ☐ |
| 25 | ScientificDiscoveryAgent | ch13_healthcare | ☐ |
| 26 | FinancialAdvisoryAgent | ch14_financial | ☐ |
| 27 | LegalIntelligenceAgent | ch14_financial | ☐ |
| 28 | EducationIntelligenceAgent | ch15_education | ☐ |
| 29 | CollectiveIntelligenceAgent | ch15_education | ☐ |
| 30 | EmbodiedIntelligenceAgent | ch16_embodied | ☐ |
| 31 | DomainTransformingAgent | ch16_embodied | ☐ |
