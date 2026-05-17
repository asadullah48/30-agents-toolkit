from agents.ch06_knowledge.knowledge_retrieval import KnowledgeRetrievalAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_knowledge_agent_responds():
    agent = KnowledgeRetrievalAgent(llm=LLMClient(provider="mock"))
    result = agent.run(AgentInput(task="What is Python?"))
    assert result.success is True
    assert result.agent_name == "KnowledgeRetrievalAgent"


def test_knowledge_agent_ingest_and_retrieve():
    agent = KnowledgeRetrievalAgent(llm=LLMClient(provider="mock", mock_response="Python is a language"))
    agent.ingest("Python is a high-level programming language", {"topic": "python"})
    result = agent.run(AgentInput(task="Tell me about Python"))
    assert "doc_count" in result.metadata
