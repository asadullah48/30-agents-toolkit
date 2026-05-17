from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are an embodied intelligence agent operating a perceive-plan-act loop.
For each cycle respond with:
PERCEIVE: <observations from environment>
PLAN: <intended actions>
ACT: <actions taken>
STATE: <updated world state>"""


class EmbodiedIntelligenceAgent(BaseAgent):
    name = "EmbodiedIntelligenceAgent"
    description = "Perceive-plan-act loop with persistent world state tracking"

    def __init__(self, llm=None):
        super().__init__(llm)
        self.world_state: dict = {}

    def run(self, inp: AgentInput) -> AgentOutput:
        env = inp.context.get("environment", {})
        self.world_state.update(env)
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Environment: {self.world_state}\nTask: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"world_state": self.world_state},
        )
