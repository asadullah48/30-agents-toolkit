from agents.ch12_ethical.explainable_agent import ExplainableAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_explainable_agent_marks_explainable():
    agent = ExplainableAgent(llm=LLMClient(provider="mock", mock_response="DECISION: A REASONING: 1, 2, 3"))
    result = agent.run(AgentInput(task="Should I use microservices?"))
    assert result.success is True
    assert result.metadata["explainable"] is True
