from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput


class ChainOrchestrator(BaseAgent):
    name = "ChainOrchestrator"
    description = "Runs a list of agents sequentially, passing output as next input"

    def __init__(self, llm=None, agents: list[BaseAgent] | None = None):
        super().__init__(llm)
        self.agents = agents or []

    def run(self, inp: AgentInput) -> AgentOutput:
        current_input = inp
        results = []
        for agent in self.agents:
            output = agent.run(current_input)
            results.append({"agent": agent.name, "result": output.result})
            current_input = AgentInput(task=output.result, context=inp.context)
        return AgentOutput(
            result=current_input.task,
            agent_name=self.name,
            metadata={"chain": results, "steps": len(results)},
        )
