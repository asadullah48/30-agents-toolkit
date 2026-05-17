import re
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are an autonomous decision-making agent.
Evaluate options, reason through trade-offs, and commit to a clear decision.
Format: DECISION: <choice> / REASONING: <why> / CONFIDENCE: <high|medium|low>"""


class AutonomousDecisionAgent(BaseAgent):
    name = "AutonomousDecisionAgent"
    description = "Makes autonomous decisions by evaluating options and trade-offs"

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": inp.task}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"reasoning": response, "task": inp.task},
        )
