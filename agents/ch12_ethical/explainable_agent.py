from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are an explainable AI agent. For every decision or answer:
1. State your DECISION or ANSWER clearly
2. Explain your STEP-BY-STEP REASONING
3. List KEY FACTORS that influenced your decision
4. Note LIMITATIONS or UNCERTAINTY"""


class ExplainableAgent(BaseAgent):
    name = "ExplainableAgent"
    description = "Returns decision with full step-by-step explanation and key factors"

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": inp.task}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"explainable": True, "task": inp.task},
        )
