from agents.ch11_multimodal.physical_sensing import PhysicalSensingAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_physical_sensing_with_data():
    agent = PhysicalSensingAgent(llm=LLMClient(provider="mock", mock_response="Anomaly detected at temp sensor"))
    result = agent.run(AgentInput(
        task="Detect anomalies",
        context={"sensor_data": {"temperature": 95, "pressure": 1.2, "humidity": 45}}
    ))
    assert result.success is True
    assert result.metadata["sensor_count"] == 3
