from agents.ch08_reasoning.data_analysis import DataAnalysisAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_data_analysis_with_dict_data():
    agent = DataAnalysisAgent(llm=LLMClient(provider="mock", mock_response="Mean: 5, Trend: up"))
    result = agent.run(AgentInput(
        task="Find trends",
        context={"data": {"values": [1, 2, 3, 4, 5]}}
    ))
    assert result.success is True
    assert result.metadata["data_type"] == "dict"


def test_data_analysis_with_string_task():
    agent = DataAnalysisAgent(llm=LLMClient(provider="mock"))
    result = agent.run(AgentInput(task="Analyze: revenue grew 20% YoY"))
    assert result.metadata["data_type"] == "str"
