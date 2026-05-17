from agents.ch06_knowledge.document_intelligence import DocumentIntelligenceAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_document_agent_analyzes_document():
    agent = DocumentIntelligenceAgent(llm=LLMClient(provider="mock", mock_response="Key insight: X"))
    result = agent.run(AgentInput(
        task="Analyze this",
        context={"document": "Python was created in 1991 by Guido van Rossum."}
    ))
    assert result.success is True
    assert result.metadata["document_length"] > 0


def test_document_agent_uses_task_when_no_document():
    agent = DocumentIntelligenceAgent(llm=LLMClient(provider="mock"))
    result = agent.run(AgentInput(task="Short document text"))
    assert result.success is True
