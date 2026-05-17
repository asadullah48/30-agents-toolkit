"""Central registry of all 31 agents with UI metadata."""
from __future__ import annotations

import importlib
from dataclasses import dataclass, field


@dataclass
class AgentMeta:
    id: str
    name: str
    module: str
    pattern: str
    description: str
    example_task: str
    chapter_key: str
    chapter_title: str
    context_fields: list[str] = field(default_factory=list)
    is_stateful: bool = False
    special_setup: str = ""  # "workflow" | "chain" | ""

    @property
    def agent_class(self):
        mod = importlib.import_module(self.module)
        return getattr(mod, self.name)

    @property
    def chapter_num(self) -> str:
        return self.chapter_key.replace("ch", "")


CHAPTERS: list[dict] = [
    {
        "key": "ch05", "title": "Ch 05 - Agent Foundations", "color": "#1E50A0",
        "agents": [
            AgentMeta(id="autonomous_decision", name="AutonomousDecisionAgent",
                module="agents.ch05_foundations.autonomous_decision",
                pattern="Goal-Directed LLM Inference",
                description="Makes goal-directed decisions by framing the LLM as an autonomous decision-maker. Best for single-shot, clarity-critical decisions.",
                example_task="Decide the best database engine for a write-heavy IoT workload with 10,000 sensors.",
                chapter_key="ch05", chapter_title="Agent Foundations"),
            AgentMeta(id="planning_agent", name="PlanningAgent",
                module="agents.ch05_foundations.planning_agent",
                pattern="Hierarchical Task Decomposition",
                description="Breaks complex goals into ordered, numbered steps. Output stored in result and metadata['plan'].",
                example_task="Plan the migration of a 5-year-old Django monolith to microservices.",
                chapter_key="ch05", chapter_title="Agent Foundations"),
            AgentMeta(id="memory_augmented", name="MemoryAugmentedAgent",
                module="agents.ch05_foundations.memory_augmented",
                pattern="Dual-Store Memory (Short + Long Term)",
                description="Combines a deque short-term memory with ChromaDB long-term vector storage. Retrieves semantically relevant past context on every run.",
                example_task="What are the best practices for writing async Python code?",
                chapter_key="ch05", chapter_title="Agent Foundations", is_stateful=True),
        ],
    },
    {
        "key": "ch06", "title": "Ch 06 - Knowledge Agents", "color": "#2E8B57",
        "agents": [
            AgentMeta(id="knowledge_retrieval", name="KnowledgeRetrievalAgent",
                module="agents.ch06_knowledge.knowledge_retrieval",
                pattern="Retrieval-Augmented Generation (RAG)",
                description="Classic RAG pipeline: ingest documents, embed in ChromaDB, retrieve top-k passages as LLM context.",
                example_task="What are the main risks of eventual consistency in distributed systems?",
                chapter_key="ch06", chapter_title="Knowledge Agents"),
            AgentMeta(id="document_intelligence", name="DocumentIntelligenceAgent",
                module="agents.ch06_knowledge.document_intelligence",
                pattern="Structured Extraction from Unstructured Text",
                description="Extracts entities, dates, relationships, and key facts from unstructured text. Returns structured JSON via metadata.",
                example_task="Extract parties, dates, and obligations from: Service Agreement dated Jan 15 2026 between Acme Corp and Beta Ltd. Acme delivers software by March 1; Beta pays $50,000 on delivery.",
                chapter_key="ch06", chapter_title="Knowledge Agents"),
            AgentMeta(id="scientific_research", name="ScientificResearchAgent",
                module="agents.ch06_knowledge.scientific_research",
                pattern="Multi-Source Synthesis",
                description="Synthesises research findings into hypothesis, evidence, and conclusion sections.",
                example_task="Synthesise research on transformer attention mechanisms and their computational complexity trade-offs.",
                chapter_key="ch06", chapter_title="Knowledge Agents"),
        ],
    },
    {
        "key": "ch07", "title": "Ch 07 - Orchestration Agents", "color": "#8B4513",
        "agents": [
            AgentMeta(id="tool_using", name="ToolUsingAgent",
                module="agents.ch07_orchestration.tool_using",
                pattern="ReAct (Reason + Act Loop)",
                description="Implements THINK -> ACT -> OBSERVE cycles. Registered tools are called by the LLM; results feed back until SOLUTION: is emitted.",
                example_task="Calculate compound interest on $10,000 at 7% annually for 10 years, then summarise the result.",
                chapter_key="ch07", chapter_title="Orchestration Agents"),
            AgentMeta(id="chain_orchestrator", name="ChainOrchestrator",
                module="agents.ch07_orchestration.chain_orchestrator",
                pattern="Sequential Pipeline",
                description="Pipes agents sequentially: each agents output is the next agents input. UI configures an analysis then summary two-stage chain.",
                example_task="Analyse the pros and cons of GraphQL vs REST, then produce a concise executive summary.",
                chapter_key="ch07", chapter_title="Orchestration Agents", special_setup="chain"),
            AgentMeta(id="agentic_workflow", name="AgenticWorkflowSystem",
                module="agents.ch07_orchestration.agentic_workflow",
                pattern="Directed Acyclic Graph (DAG) Workflow",
                description="Builder API for DAG workflows. UI pre-configures a decision -> planning path.",
                example_task="Should a startup with 5 engineers adopt Kubernetes now or wait until they scale to 20?",
                chapter_key="ch07", chapter_title="Orchestration Agents", special_setup="workflow"),
        ],
    },
    {
        "key": "ch08", "title": "Ch 08 - Reasoning Agents", "color": "#6A0DAD",
        "agents": [
            AgentMeta(id="data_analysis", name="DataAnalysisAgent",
                module="agents.ch08_reasoning.data_analysis",
                pattern="Statistical Reasoning with LLM",
                description="Applies data-analyst reasoning to natural-language dataset descriptions. Produces insights and visualisation suggestions.",
                example_task="Analyse this sales data: Q1=$120k, Q2=$145k, Q3=$98k, Q4=$167k. Identify trends and explain the Q3 dip.",
                chapter_key="ch08", chapter_title="Reasoning Agents"),
            AgentMeta(id="verification_agent", name="VerificationAgent",
                module="agents.ch08_reasoning.verification_agent",
                pattern="Claim Verification via RAG",
                description="Classifies claims as SUPPORTED / CONTRADICTED / INSUFFICIENT_EVIDENCE after retrieving relevant passages.",
                example_task="Verify: Python is generally slower than JavaScript for CPU-intensive computation.",
                chapter_key="ch08", chapter_title="Reasoning Agents"),
            AgentMeta(id="general_problem_solver", name="GeneralProblemSolver",
                module="agents.ch08_reasoning.general_problem_solver",
                pattern="Chain-of-Thought Decomposition",
                description="Multi-stage CoT: understand -> analyse -> sub-problems -> solutions -> evaluate -> recommend. Domain-agnostic.",
                example_task="How should a 10-person startup decide whether to build vs buy their authentication system?",
                chapter_key="ch08", chapter_title="Reasoning Agents"),
        ],
    },
    {
        "key": "ch09", "title": "Ch 09 - Software Dev Agents", "color": "#B8860B",
        "agents": [
            AgentMeta(id="code_generation", name="CodeGenerationAgent",
                module="agents.ch09_software_dev.code_generation",
                pattern="Spec-to-Code with Docstring and Tests",
                description="Generates Python functions with type hints, docstrings, and unit tests from a natural language specification.",
                example_task="Generate a Python function that implements an LRU cache with a configurable max size.",
                chapter_key="ch09", chapter_title="Software Dev Agents"),
            AgentMeta(id="security_hardened", name="SecurityHardenedAgent",
                module="agents.ch09_software_dev.security_hardened",
                pattern="Input Validation + Prompt Injection Defense",
                description="Pre-screens inputs for prompt injection patterns before any LLM call. Blocked inputs return an error immediately.",
                example_task="Explain the SOLID principles of object-oriented design.",
                chapter_key="ch09", chapter_title="Software Dev Agents"),
            AgentMeta(id="self_improving", name="SelfImprovingAgent",
                module="agents.ch09_software_dev.self_improving",
                pattern="Generate -> Critique -> Revise (GCR Loop)",
                description="Three-pass refinement: generate an answer, critique it for quality, then revise based on the critique.",
                example_task="Explain distributed consensus algorithms (Raft and Paxos) and their key differences.",
                chapter_key="ch09", chapter_title="Software Dev Agents"),
        ],
    },
    {
        "key": "ch10", "title": "Ch 10 - Conversational Agents", "color": "#DC143C",
        "agents": [
            AgentMeta(id="conversational", name="ConversationalAgent",
                module="agents.ch10_conversational.conversational_agent",
                pattern="Stateful Multi-Turn Dialogue",
                description="Maintains full conversation history across runs in this session. Ask follow-up questions and the agent remembers context.",
                example_task="Hello! I am exploring Python async programming. Can you start with the basics?",
                chapter_key="ch10", chapter_title="Conversational Agents", is_stateful=True),
            AgentMeta(id="content_creation", name="ContentCreationAgent",
                module="agents.ch10_conversational.content_creation",
                pattern="Structured Long-Form Generation",
                description="Generates structured long-form content (blog, report, email) with configurable tone and length.",
                example_task="Write a 400-word technical blog post on vector databases and why they matter for AI applications.",
                chapter_key="ch10", chapter_title="Conversational Agents"),
            AgentMeta(id="recommendation", name="RecommendationAgent",
                module="agents.ch10_conversational.recommendation_agent",
                pattern="Preference-Profile Recommendation",
                description="Builds a user preference profile from interaction history and personalises future recommendations.",
                example_task="Recommend a Python web framework for a team that values simplicity, fast development, and good async support.",
                chapter_key="ch10", chapter_title="Conversational Agents", is_stateful=True),
        ],
    },
    {
        "key": "ch11", "title": "Ch 11 - Multimodal Agents", "color": "#008B8B",
        "agents": [
            AgentMeta(id="vision_language", name="VisionLanguageAgent",
                module="agents.ch11_multimodal.vision_language",
                pattern="Image Description + Visual QA",
                description="Processes images from context, describes content, and answers questions grounded in visual information.",
                example_task="Describe the key objects in this image and identify any visible text.",
                chapter_key="ch11", chapter_title="Multimodal Agents",
                context_fields=["image_url"]),
            AgentMeta(id="audio_processing", name="AudioProcessingAgent",
                module="agents.ch11_multimodal.audio_processing",
                pattern="Audio Transcription + Analysis",
                description="Transcribes audio content then analyses the transcript for sentiment, topics, and action items.",
                example_task="Transcribe and summarise this meeting recording, identifying key decisions and action items.",
                chapter_key="ch11", chapter_title="Multimodal Agents",
                context_fields=["audio_description"]),
            AgentMeta(id="physical_sensing", name="PhysicalSensingAgent",
                module="agents.ch11_multimodal.physical_sensing",
                pattern="Sensor Fusion + Anomaly Detection",
                description="Interprets structured sensor readings, detects anomalies, and recommends corrective actions.",
                example_task="Analyse these sensor readings and identify anomalies: temp=95C, vibration=HIGH, pressure=nominal.",
                chapter_key="ch11", chapter_title="Multimodal Agents",
                context_fields=["sensor_data"]),
        ],
    },
    {
        "key": "ch12", "title": "Ch 12 - Ethical AI Agents", "color": "#4B0082",
        "agents": [
            AgentMeta(id="ethical_reasoning", name="EthicalReasoningAgent",
                module="agents.ch12_ethical.ethical_reasoning",
                pattern="Multi-Framework Ethical Analysis",
                description="Evaluates decisions through Utilitarian, Deontological, Virtue Ethics, and Care Ethics frameworks, then synthesises a verdict.",
                example_task="Should a company deploy a hiring algorithm that increases efficiency by 30% but shows a 5% bias against certain demographic groups?",
                chapter_key="ch12", chapter_title="Ethical AI Agents"),
            AgentMeta(id="explainable", name="ExplainableAgent",
                module="agents.ch12_ethical.explainable_agent",
                pattern="Chain-of-Thought with Reasoning Trace",
                description="Produces mandatory reasoning traces: Observation -> Hypothesis -> Evidence -> Conclusion. Fully auditable.",
                example_task="Should a fintech startup migrate to microservices now? Explain your full reasoning.",
                chapter_key="ch12", chapter_title="Ethical AI Agents"),
        ],
    },
    {
        "key": "ch13", "title": "Ch 13 - Healthcare Intelligence", "color": "#006400",
        "agents": [
            AgentMeta(id="healthcare_intelligence", name="HealthcareIntelligenceAgent",
                module="agents.ch13_healthcare.healthcare_intelligence",
                pattern="Clinical Decision Support",
                description="Synthesises clinical information with mandatory safety disclaimers. Suggests differential diagnoses and evidence-based options.",
                example_task="A 45-year-old presents with sudden chest pain radiating to the left arm, diaphoresis, and dyspnoea. What should be considered?",
                chapter_key="ch13", chapter_title="Healthcare Intelligence"),
            AgentMeta(id="scientific_discovery", name="ScientificDiscoveryAgent",
                module="agents.ch13_healthcare.scientific_discovery",
                pattern="Hypothesis Generation from Literature",
                description="Generates novel research hypotheses from domain knowledge gaps, rates testability, and suggests experimental designs.",
                example_task="Generate novel hypotheses about the relationship between gut microbiome diversity and neurodegenerative diseases.",
                chapter_key="ch13", chapter_title="Healthcare Intelligence"),
        ],
    },
    {
        "key": "ch14", "title": "Ch 14 - Financial Intelligence", "color": "#8B0000",
        "agents": [
            AgentMeta(id="financial_advisory", name="FinancialAdvisoryAgent",
                module="agents.ch14_financial.financial_advisory",
                pattern="Risk-Profiled Portfolio Analysis",
                description="Analyses investment portfolios against user risk profiles. Recommends rebalancing using Modern Portfolio Theory.",
                example_task="Analyse: 70% US tech stocks, 20% crypto, 10% bonds. Investor: age 52, retiring in 8 years, moderate risk tolerance.",
                chapter_key="ch14", chapter_title="Financial Intelligence"),
            AgentMeta(id="legal_intelligence", name="LegalIntelligenceAgent",
                module="agents.ch14_financial.legal_intelligence",
                pattern="Legal Document Analysis + Risk Extraction",
                description="Interprets contracts and legal documents. Identifies obligations and risks rated LOW/MEDIUM/HIGH/CRITICAL.",
                example_task="Review this clause: Provider shall not be liable for any indirect, incidental, special, or consequential damages, even if advised of the possibility of such damages.",
                chapter_key="ch14", chapter_title="Financial Intelligence"),
        ],
    },
    {
        "key": "ch15", "title": "Ch 15 - Education Intelligence", "color": "#FF6347",
        "agents": [
            AgentMeta(id="education_intelligence", name="EducationIntelligenceAgent",
                module="agents.ch15_education.education_intelligence",
                pattern="Adaptive Personalised Instruction",
                description="Adapts explanations to learner level and style. Uses Socratic questioning to verify comprehension.",
                example_task="Explain neural networks and backpropagation to a beginner who knows only basic algebra.",
                chapter_key="ch15", chapter_title="Education Intelligence"),
            AgentMeta(id="collective_intelligence", name="CollectiveIntelligenceAgent",
                module="agents.ch15_education.collective_intelligence",
                pattern="Multi-Perspective Synthesis",
                description="Generates N independent perspectives (expert, skeptic, pragmatist, novice) then synthesises a consensus answer.",
                example_task="Is GraphQL better than REST for mobile applications? Consider all perspectives.",
                chapter_key="ch15", chapter_title="Education Intelligence"),
        ],
    },
    {
        "key": "ch16", "title": "Ch 16 - Embodied & Domain-Transforming", "color": "#2F4F4F",
        "agents": [
            AgentMeta(id="embodied_intelligence", name="EmbodiedIntelligenceAgent",
                module="agents.ch16_embodied.embodied_intelligence",
                pattern="Physical World Reasoning + Action Planning",
                description="Plans physical action sequences to achieve goals in described environments. Enforces spatial and safety constraints.",
                example_task="A robot arm is above a table with: red box (left), blue sphere (center), green cylinder (right). Plan actions to stack the box on the cylinder.",
                chapter_key="ch16", chapter_title="Embodied & Domain-Transforming"),
            AgentMeta(id="domain_transforming", name="DomainTransformingAgent",
                module="agents.ch16_embodied.domain_transforming",
                pattern="Cross-Domain Analogical Transfer",
                description="Identifies structural analogies between domains and transfers solution patterns to generate novel cross-domain insights.",
                example_task="Apply biological immune system patterns (antigen detection, memory cells, adaptive response) to design a cybersecurity threat detection system.",
                chapter_key="ch16", chapter_title="Embodied & Domain-Transforming"),
        ],
    },
]

_AGENT_MAP: dict[str, AgentMeta] = {
    agent.id: agent
    for chapter in CHAPTERS
    for agent in chapter["agents"]
}

ALL_AGENTS: list[AgentMeta] = list(_AGENT_MAP.values())


def get_agent_meta(agent_id: str) -> AgentMeta:
    return _AGENT_MAP[agent_id]


def all_agent_ids() -> list[str]:
    return list(_AGENT_MAP.keys())
