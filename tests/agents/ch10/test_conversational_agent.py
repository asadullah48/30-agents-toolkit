from agents.ch10_conversational.conversational_agent import ConversationalAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_conversational_agent_responds():
    agent = ConversationalAgent(llm=LLMClient(provider="mock", mock_response="Hello!"))
    result = agent.run(AgentInput(task="Hi there"))
    assert result.success is True
    assert result.metadata["turn"] >= 1


def test_conversational_agent_resets():
    agent = ConversationalAgent(llm=LLMClient(provider="mock"))
    agent.run(AgentInput(task="First"))
    agent.reset()
    assert len(agent.memory.get_all()) == 0
