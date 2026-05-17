from agents.ch05_foundations.memory_augmented import MemoryAugmentedAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_memory_agent_responds():
    agent = MemoryAugmentedAgent(llm=LLMClient(provider="mock"))
    result = agent.run(AgentInput(task="Hello"))
    assert result.success is True
    assert result.agent_name == "MemoryAugmentedAgent"


def test_memory_agent_accumulates_messages():
    agent = MemoryAugmentedAgent(llm=LLMClient(provider="mock"))
    agent.run(AgentInput(task="First message"))
    result = agent.run(AgentInput(task="Second message"))
    assert result.metadata["memory_length"] >= 2


def test_memory_agent_clear():
    agent = MemoryAugmentedAgent(llm=LLMClient(provider="mock"))
    agent.run(AgentInput(task="Something"))
    agent.clear_memory()
    assert len(agent.memory.get_all()) == 0
