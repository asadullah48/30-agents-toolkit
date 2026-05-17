import pytest

from core.base_agent import BaseAgent
from core.llm_client import LLMClient
from core.types import AgentInput, AgentOutput


class EchoAgent(BaseAgent):
    name = "EchoAgent"
    description = "Echoes the task back"

    def run(self, inp: AgentInput) -> AgentOutput:
        return AgentOutput(result=f"Echo: {inp.task}", agent_name=self.name)


def test_base_agent_subclass_runs():
    agent = EchoAgent(llm=LLMClient(provider="mock"))
    result = agent.run(AgentInput(task="hello"))
    assert result.result == "Echo: hello"
    assert result.agent_name == "EchoAgent"


def test_base_agent_cannot_be_instantiated_directly():
    with pytest.raises(TypeError):
        BaseAgent(llm=LLMClient(provider="mock"))


def test_base_agent_has_llm_client():
    agent = EchoAgent(llm=LLMClient(provider="mock"))
    assert agent.llm is not None
