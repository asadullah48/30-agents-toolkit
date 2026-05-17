from agents.ch05_foundations.autonomous_decision import AutonomousDecisionAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_agent_returns_decision():
    agent = AutonomousDecisionAgent(llm=LLMClient(provider="mock", mock_response="Decision: Option A"))
    result = agent.run(AgentInput(task="Should I use REST or GraphQL?"))
    assert result.success is True
    assert result.agent_name == "AutonomousDecisionAgent"


def test_agent_includes_reasoning_in_metadata():
    agent = AutonomousDecisionAgent(llm=LLMClient(provider="mock", mock_response="I choose B because X"))
    result = agent.run(AgentInput(task="Pick a database"))
    assert "reasoning" in result.metadata
    assert result.metadata["reasoning"] == "I choose B because X"
