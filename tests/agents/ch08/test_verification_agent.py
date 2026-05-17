from agents.ch08_reasoning.verification_agent import VerificationAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_verification_detects_pass():
    agent = VerificationAgent(llm=LLMClient(provider="mock", mock_response="VERDICT: PASS | CONFIDENCE: high | REASONING: solid evidence"))
    result = agent.run(AgentInput(task="Water boils at 100C at sea level"))
    assert result.metadata["verdict"] == "PASS"


def test_verification_detects_fail():
    agent = VerificationAgent(llm=LLMClient(provider="mock", mock_response="VERDICT: FAIL | CONFIDENCE: high | REASONING: false claim"))
    result = agent.run(AgentInput(task="The sun orbits the Earth"))
    assert result.metadata["verdict"] == "FAIL"
