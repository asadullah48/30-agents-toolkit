from agents.ch06_knowledge.scientific_research import ScientificResearchAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_scientific_agent_returns_structured_response():
    mock = "HYPOTHESIS: X causes Y\nMETHOD: Experiment\nEXPECTED_RESULTS: Z\nCONCLUSION: Confirmed"
    agent = ScientificResearchAgent(llm=LLMClient(provider="mock", mock_response=mock))
    result = agent.run(AgentInput(task="Does exercise reduce stress?"))
    assert result.success is True
    assert result.metadata["research_topic"] == "Does exercise reduce stress?"
