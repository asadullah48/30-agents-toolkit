from agents.ch15_education.collective_intelligence import CollectiveIntelligenceAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_collective_agent_collects_perspectives():
    agent = CollectiveIntelligenceAgent(llm=LLMClient(provider="mock", mock_response="Balanced view"))
    result = agent.run(AgentInput(task="Should we adopt AI in schools?"))
    assert result.success is True
    assert result.metadata["persona_count"] == 3
    assert len(result.metadata["perspectives"]) == 3
