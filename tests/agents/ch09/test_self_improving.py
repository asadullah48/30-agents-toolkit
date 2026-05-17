from agents.ch09_software_dev.self_improving import SelfImprovingAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_self_improving_returns_revised():
    agent = SelfImprovingAgent(llm=LLMClient(provider="mock", mock_response="Improved answer"))
    result = agent.run(AgentInput(task="Explain recursion"))
    assert result.success is True
    assert result.agent_name == "SelfImprovingAgent"
    assert "first_draft" in result.metadata
    assert "critique" in result.metadata
