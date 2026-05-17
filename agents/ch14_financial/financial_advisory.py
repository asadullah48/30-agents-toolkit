from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a financial advisory agent. DISCLAIMER: For informational purposes only.
Not financial advice. Always consult a licensed financial advisor.
Analyze portfolios considering: risk tolerance, diversification, compliance, market conditions."""


class FinancialAdvisoryAgent(BaseAgent):
    name = "FinancialAdvisoryAgent"
    description = "Portfolio analysis with compliance-aware recommendations"

    def run(self, inp: AgentInput) -> AgentOutput:
        portfolio = inp.context.get("portfolio", {})
        risk_tolerance = inp.context.get("risk_tolerance", "moderate")
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Portfolio: {portfolio}\nRisk: {risk_tolerance}\nQuery: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"risk_tolerance": risk_tolerance, "disclaimer": "Not financial advice"},
        )
