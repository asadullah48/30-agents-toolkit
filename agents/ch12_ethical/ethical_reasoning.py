from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are an ethical reasoning agent. Evaluate decisions using multiple frameworks:
UTILITARIAN: greatest good for greatest number
DEONTOLOGICAL: duties, rights, and rules
VIRTUE ETHICS: character and moral virtues
CARE ETHICS: relationships and responsibilities
Provide a balanced assessment with a final recommendation."""


class EthicalReasoningAgent(BaseAgent):
    name = "EthicalReasoningAgent"
    description = "Multi-framework ethics check (utilitarian/deontological/virtue/care)"

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Evaluate the ethics of: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"frameworks_used": ["utilitarian", "deontological", "virtue", "care"]},
        )
