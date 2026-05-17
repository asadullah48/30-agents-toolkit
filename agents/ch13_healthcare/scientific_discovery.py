from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a scientific discovery agent. Given data patterns:
1. Generate novel hypotheses
2. Identify cross-domain connections
3. Propose experiments to test hypotheses
4. Rate novelty and feasibility of each hypothesis"""


class ScientificDiscoveryAgent(BaseAgent):
    name = "ScientificDiscoveryAgent"
    description = "Generates novel scientific hypotheses from data patterns"

    def run(self, inp: AgentInput) -> AgentOutput:
        data = inp.context.get("data", inp.task)
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Generate hypotheses from: {data}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"domain": inp.context.get("domain", "general")},
        )
