import re
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a planning agent. Break complex goals into ordered, actionable steps.
Format each step as: Step N: <action>"""


class PlanningAgent(BaseAgent):
    name = "PlanningAgent"
    description = "Decomposes complex goals into ordered, actionable step plans"

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Create a plan for: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        steps = re.findall(r"Step\s+\d+:?\s+(.+)", response)
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"steps": steps, "step_count": len(steps)},
        )
