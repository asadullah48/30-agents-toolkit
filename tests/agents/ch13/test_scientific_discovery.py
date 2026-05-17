from agents.ch13_healthcare.scientific_discovery import ScientificDiscoveryAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_discovery_agent_generates_hypotheses():
    agent = ScientificDiscoveryAgent(llm=LLMClient(provider="mock", mock_response="Hypothesis 1: X causes Y"))
    result = agent.run(AgentInput(
        task="Analyze patterns",
        context={"data": "correlation between sleep and performance", "domain": "neuroscience"}
    ))
    assert result.success is True
    assert result.metadata["domain"] == "neuroscience"
