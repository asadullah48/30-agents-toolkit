from agents.ch12_ethical.ethical_reasoning import EthicalReasoningAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_ethical_agent_returns_frameworks():
    agent = EthicalReasoningAgent(llm=LLMClient(provider="mock", mock_response="Ethically balanced analysis"))
    result = agent.run(AgentInput(task="Is surveillance ethical?"))
    assert result.success is True
    assert "utilitarian" in result.metadata["frameworks_used"]
    assert "deontological" in result.metadata["frameworks_used"]
