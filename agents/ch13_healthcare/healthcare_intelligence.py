from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a clinical decision support agent. IMPORTANT DISCLAIMER:
This system provides informational support only and does NOT replace clinical judgment.
Always defer final medical decisions to qualified healthcare professionals.
Structure: OBSERVATIONS: | DIFFERENTIAL: | RECOMMENDED_WORKUP: | DISCLAIMER:"""


class HealthcareIntelligenceAgent(BaseAgent):
    name = "HealthcareIntelligenceAgent"
    description = "Clinical decision support — always defers final decisions to clinicians"

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": inp.task}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"disclaimer": "Not a substitute for professional medical advice"},
        )
