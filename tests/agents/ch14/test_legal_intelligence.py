from agents.ch14_financial.legal_intelligence import LegalIntelligenceAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_legal_agent_includes_disclaimer():
    agent = LegalIntelligenceAgent(llm=LLMClient(provider="mock", mock_response="Case law: Smith v Jones"))
    result = agent.run(AgentInput(
        task="Research contract law",
        context={"jurisdiction": "US-Federal"}
    ))
    assert result.success is True
    assert result.metadata["jurisdiction"] == "US-Federal"
    assert result.metadata["disclaimer"] == "Not legal advice"
