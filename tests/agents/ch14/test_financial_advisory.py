from agents.ch14_financial.financial_advisory import FinancialAdvisoryAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_financial_agent_includes_disclaimer():
    agent = FinancialAdvisoryAgent(llm=LLMClient(provider="mock", mock_response="Diversify your portfolio"))
    result = agent.run(AgentInput(
        task="Review my portfolio",
        context={"portfolio": {"stocks": 60, "bonds": 40}, "risk_tolerance": "conservative"}
    ))
    assert result.success is True
    assert result.metadata["disclaimer"] == "Not financial advice"
    assert result.metadata["risk_tolerance"] == "conservative"
