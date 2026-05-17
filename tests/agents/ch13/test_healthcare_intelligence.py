from agents.ch13_healthcare.healthcare_intelligence import HealthcareIntelligenceAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_healthcare_agent_includes_disclaimer():
    agent = HealthcareIntelligenceAgent(llm=LLMClient(provider="mock", mock_response="DISCLAIMER: consult a doctor"))
    result = agent.run(AgentInput(task="Patient presents with chest pain"))
    assert result.success is True
    assert "disclaimer" in result.metadata
