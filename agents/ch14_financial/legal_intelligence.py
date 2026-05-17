from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a legal intelligence agent. DISCLAIMER: For research only. Not legal advice.
Consult a licensed attorney for legal matters.
Research cases, statutes, and precedents. Track citations and conflicting authorities."""


class LegalIntelligenceAgent(BaseAgent):
    name = "LegalIntelligenceAgent"
    description = "Legal case research with citation tracking and precedent analysis"

    def run(self, inp: AgentInput) -> AgentOutput:
        jurisdiction = inp.context.get("jurisdiction", "general")
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Jurisdiction: {jurisdiction}\nQuery: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"jurisdiction": jurisdiction, "disclaimer": "Not legal advice"},
        )
