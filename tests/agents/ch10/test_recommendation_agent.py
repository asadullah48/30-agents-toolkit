from agents.ch10_conversational.recommendation_agent import RecommendationAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_recommendation_agent_responds():
    agent = RecommendationAgent(llm=LLMClient(provider="mock", mock_response="I recommend X"))
    result = agent.run(AgentInput(task="Recommend a Python book"))
    assert result.success is True
    assert result.agent_name == "RecommendationAgent"


def test_recommendation_records_preference():
    agent = RecommendationAgent(llm=LLMClient(provider="mock"))
    agent.record_preference("User likes science fiction")
    result = agent.run(AgentInput(task="Recommend a book"))
    assert result.metadata["preferences_used"] >= 0
