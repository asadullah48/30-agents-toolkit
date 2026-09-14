# 30 Agents Toolkit

> **31 production-ready AI agent architectures** -- from foundations to embodied intelligence.
> Inspired by *30 Agents Every AI Engineer Must Build* (Packt, 2026).

[![Tests](https://img.shields.io/badge/tests-70%20passing-22c55e)](tests/)
[![Python](https://img.shields.io/badge/python-3.12%2B-3776AB)](pyproject.toml)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B)](interface/app.py)

---

## Quick Start (3 commands)

```bash
git clone https://github.com/asadullah48/30-agents-toolkit
cd 30-agents-toolkit
uv sync
uv run streamlit run interface/app.py
```

Open **http://localhost:8501** -- select any agent, type a task, click **Run Agent**.  
No API key needed: Mock mode works out of the box.

---

## Global Installation

Install once, use from any directory on your machine:

```bash
# Option A: editable install (recommended for development)
pip install -e .
agents-toolkit          # launches the UI from any terminal

# Option B: uv editable install
uv pip install -e .
uv run agents-toolkit

# Option C: uv tool (isolated global install)
uv tool install .
agents-toolkit
```

Import agents in your own Python scripts after installation:

```python
from agents.ch05_foundations.planning_agent import PlanningAgent
from agents.ch08_reasoning.general_problem_solver import GeneralProblemSolver
from core.llm_client import LLMClient
from core.types import AgentInput

llm = LLMClient()   # reads ANTHROPIC_API_KEY from environment
agent = PlanningAgent(llm=llm)
result = agent.run(AgentInput(task="Plan a zero-downtime database migration."))
print(result.result)
```

---

## Streamlit UI

```bash
uv run streamlit run interface/app.py
# or after global install:
agents-toolkit
```

**Features:**
- Browse all 31 agents by chapter with design pattern badges
- Live execution with Mock (free) or Anthropic Claude (requires API key)
- Stateful agents (ConversationalAgent, MemoryAugmented) persist within a session
- Structured metadata output in collapsible JSON panels
- Run history for the current session
- Search agents by name, pattern, or description

**Setting your API key in the UI:**  
Select "Anthropic Claude" in the sidebar and paste your `sk-ant-...` key.  
It is only used for the current session and never stored on disk.

---

## Running Tests

```bash
uv run pytest                          # all 70 tests (~7s, no API key needed)
uv run pytest tests/agents/ch05/      # single chapter
uv run pytest -k "test_planning"       # single agent
uv run pytest --cov=agents --cov=core  # with coverage report
```

All 70 tests use `MockLLM` -- zero API cost, zero network calls.

---

## Agent Catalogue (31 Agents)

| # | Agent | Pattern | Chapter |
|---|-------|---------|---------|
| 1 | AutonomousDecisionAgent | Goal-Directed LLM Inference | Ch 05 Foundations |
| 2 | PlanningAgent | Hierarchical Task Decomposition | Ch 05 Foundations |
| 3 | MemoryAugmentedAgent | Dual-Store Memory (Short + Long Term) | Ch 05 Foundations |
| 4 | KnowledgeRetrievalAgent | Retrieval-Augmented Generation | Ch 06 Knowledge |
| 5 | DocumentIntelligenceAgent | Structured Extraction | Ch 06 Knowledge |
| 6 | ScientificResearchAgent | Multi-Source Synthesis | Ch 06 Knowledge |
| 7 | ToolUsingAgent | ReAct (Reason + Act Loop) | Ch 07 Orchestration |
| 8 | ChainOrchestrator | Sequential Pipeline | Ch 07 Orchestration |
| 9 | AgenticWorkflowSystem | DAG Workflow | Ch 07 Orchestration |
| 10 | DataAnalysisAgent | Statistical Reasoning with LLM | Ch 08 Reasoning |
| 11 | VerificationAgent | Claim Verification via RAG | Ch 08 Reasoning |
| 12 | GeneralProblemSolver | Chain-of-Thought Decomposition | Ch 08 Reasoning |
| 13 | CodeGenerationAgent | Spec-to-Code with Tests | Ch 09 Software Dev |
| 14 | SecurityHardenedAgent | Prompt Injection Defense | Ch 09 Software Dev |
| 15 | SelfImprovingAgent | Generate-Critique-Revise | Ch 09 Software Dev |
| 16 | ConversationalAgent | Stateful Multi-Turn Dialogue | Ch 10 Conversational |
| 17 | ContentCreationAgent | Structured Long-Form Generation | Ch 10 Conversational |
| 18 | RecommendationAgent | Preference-Profile Recommendation | Ch 10 Conversational |
| 19 | VisionLanguageAgent | Image Description + Visual QA | Ch 11 Multimodal |
| 20 | AudioProcessingAgent | Audio Transcription + Analysis | Ch 11 Multimodal |
| 21 | PhysicalSensingAgent | Sensor Fusion + Anomaly Detection | Ch 11 Multimodal |
| 22 | EthicalReasoningAgent | Multi-Framework Ethical Analysis | Ch 12 Ethical AI |
| 23 | ExplainableAgent | Reasoning Trace (XAI) | Ch 12 Ethical AI |
| 24 | HealthcareIntelligenceAgent | Clinical Decision Support | Ch 13 Healthcare |
| 25 | ScientificDiscoveryAgent | Hypothesis Generation | Ch 13 Healthcare |
| 26 | FinancialAdvisoryAgent | Risk-Profiled Portfolio Analysis | Ch 14 Financial |
| 27 | LegalIntelligenceAgent | Legal Document Risk Extraction | Ch 14 Financial |
| 28 | EducationIntelligenceAgent | Adaptive Personalised Instruction | Ch 15 Education |
| 29 | CollectiveIntelligenceAgent | Multi-Perspective Synthesis | Ch 15 Education |
| 30 | EmbodiedIntelligenceAgent | Physical World Reasoning | Ch 16 Embodied |
| 31 | DomainTransformingAgent | Cross-Domain Analogical Transfer | Ch 16 Embodied |

---

## Architecture

```
30-agents-toolkit/
|-- core/                    Shared infrastructure
|   |-- base_agent.py        BaseAgent ABC: run(AgentInput) -> AgentOutput
|   |-- llm_client.py        LLMClient: Mock / Anthropic / OpenAI backends
|   |-- memory.py            ShortTermMemory (deque) + LongTermMemory (ChromaDB)
|   |-- tools.py             ToolRegistry: decorator-based function registration
|   `-- types.py             Pydantic v2 models: AgentInput, AgentOutput, Message
|
|-- agents/                  31 agent implementations
|   |-- ch05_foundations/    Autonomous, Planning, Memory
|   |-- ch06_knowledge/      RAG, Document, Scientific Research
|   |-- ch07_orchestration/  Tool Using, Chain, DAG Workflow
|   |-- ch08_reasoning/      Data Analysis, Verification, Problem Solver
|   |-- ch09_software_dev/   Code Gen, Security, Self-Improving
|   |-- ch10_conversational/ Dialogue, Content, Recommendation
|   |-- ch11_multimodal/     Vision, Audio, Physical Sensing
|   |-- ch12_ethical/        Ethical Reasoning, Explainable AI
|   |-- ch13_healthcare/     Healthcare Intelligence, Scientific Discovery
|   |-- ch14_financial/      Financial Advisory, Legal Intelligence
|   |-- ch15_education/      Education, Collective Intelligence
|   `-- ch16_embodied/       Embodied, Domain Transforming
|
|-- interface/               Streamlit UI
|   |-- app.py               Main application (run with: streamlit run interface/app.py)
|   `-- agent_registry.py    All 31 agents with UI metadata + example tasks
|
|-- tests/                   70 pytest tests (mock LLM -- no API key needed)
|   |-- core/                13 core infrastructure tests
|   `-- agents/ch05-ch16/    57 agent behaviour tests
|
|-- examples/
|   |-- run_all.py           Run all 31 agents, print Rich results table
|   `-- generate_chapter_notes.py  Generate 12 chapter PDF notes
|
`-- docs/
    |-- plans/               Implementation plans
    `-- chapter_notes/       12 generated chapter PDFs (ch05-ch16)
```

### Core Design Principles

| Principle | Implementation |
|-----------|---------------|
| Single interface | Every agent implements `run(AgentInput) -> AgentOutput` |
| Strategy pattern | `LLMClient` swaps backends via `LLM_PROVIDER` env var |
| Zero-cost testing | `MockLLM` with configurable fixed responses |
| Composability | Agents compose via `ChainOrchestrator` and `AgenticWorkflowSystem` |
| Type safety | Pydantic v2 models for all inputs and outputs |

---

## Adding a New Agent

**Step 1:** Create `agents/chXX_name/my_agent.py`

```python
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

class MyAgent(BaseAgent):
    name = "MyAgent"
    description = "What this agent does"

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": inp.task}],
            system="You are a helpful expert.",
        )
        return AgentOutput(result=response, agent_name=self.name)
```

**Step 2:** Add test in `tests/agents/chXX/test_my_agent.py`

```python
from core.llm_client import LLMClient
from core.types import AgentInput
from agents.chXX_name.my_agent import MyAgent

def test_my_agent_runs():
    agent = MyAgent(llm=LLMClient(mock_response="expected output"))
    result = agent.run(AgentInput(task="test task"))
    assert result.success
    assert result.result == "expected output"
```

**Step 3:** Register in `interface/agent_registry.py`

```python
AgentMeta(
    id="my_agent", name="MyAgent",
    module="agents.chXX_name.my_agent",
    pattern="Your Pattern Name",
    description="One sentence description for the UI.",
    example_task="An example task that pre-fills the UI text area.",
    chapter_key="chXX", chapter_title="Your Chapter Title",
)
```

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | `mock` | `mock` / `anthropic` / `openai` |
| `ANTHROPIC_API_KEY` | -- | Required for Anthropic provider |
| `OPENAI_API_KEY` | -- | Required for OpenAI provider |
| `ANTHROPIC_MODEL` | `claude-sonnet-4-6` | Claude model to use |

Copy `.env.example` to `.env` and fill in your keys.

---

## Chapter PDF Notes

Detailed design notes for all 12 chapters are in `docs/chapter_notes/`:

```bash
uv run python examples/generate_chapter_notes.py   # regenerate all 12 PDFs
```

Each PDF covers: agent design patterns, key concepts, example inputs/outputs, and design insights.

---

## Agentic AI Alignment

This repo *is* the agentic-AI reference material, so alignment is structural
rather than aspirational:

- **Autonomy** -- every agent implements one contract, `BaseAgent.run(AgentInput) -> AgentOutput`
  (`core/base_agent.py`), and several compose autonomously: `ToolUsingAgent` runs a
  ReAct reason+act loop, `AgenticWorkflowSystem` executes a DAG of sub-agents, and
  `ChainOrchestrator` pipelines outputs between agents without a human in the loop.
- **Resilience** -- `LLMClient` (`core/llm_client.py`) abstracts Mock/Anthropic/OpenAI
  behind one interface via `LLM_PROVIDER`, so a provider outage or key issue doesn't
  require touching agent code; all 31 agents are pinned to Pydantic v2 I/O types
  (`core/types.py`), and 70 tests run entirely against `MockLLM` -- zero network
  dependency for CI.
- **Adaptivity** -- `MemoryAugmentedAgent` pairs short-term (deque) and long-term
  (ChromaDB) memory (`core/memory.py`); `SelfImprovingAgent` implements a
  generate-critique-revise loop; `ToolRegistry` (`core/tools.py`) lets any agent pick
  up new capabilities via decorator registration, no core changes required.

## Roadmap

- [ ] Real multi-agent handoff between the catalogued agents (today they compose via
      `ChainOrchestrator`/`AgenticWorkflowSystem`, but no agent currently calls another
      agent as a tool)
- [ ] Persist `LongTermMemory` beyond a session (currently ChromaDB, in-process)
- [ ] Add an OpenTelemetry-style trace export alongside `ExplainableAgent`'s reasoning trace
- [ ] CI workflow running the 70-test suite on push

## Author

Built by **Asadullah Shafique**

Explore my portfolio showcasing Agentic AI projects and real-world applications:
[asadullahshafique-devunity.vercel.app](https://asadullahshafique-devunity.vercel.app)

## License

MIT -- see [LICENSE](LICENSE)

---

*Built with Claude Code -- 31 agents, 70 tests, Streamlit UI, 12 chapter PDFs.*
