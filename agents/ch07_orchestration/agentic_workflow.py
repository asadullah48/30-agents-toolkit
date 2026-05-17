from typing import Callable
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput


class AgenticWorkflowSystem(BaseAgent):
    name = "AgenticWorkflowSystem"
    description = "DAG of agents with conditional branching based on output"

    def __init__(self, llm=None):
        super().__init__(llm)
        self._nodes: dict[str, BaseAgent] = {}
        self._edges: dict[str, list[tuple[Callable, str]]] = {}
        self._start: str | None = None

    def add_node(self, name: str, agent: BaseAgent) -> None:
        self._nodes[name] = agent

    def add_edge(self, from_node: str, to_node: str, condition: Callable = lambda _: True) -> None:
        self._edges.setdefault(from_node, []).append((condition, to_node))

    def set_start(self, name: str) -> None:
        self._start = name

    def run(self, inp: AgentInput) -> AgentOutput:
        if not self._start:
            return AgentOutput(result="No start node defined", agent_name=self.name, success=False)
        current = self._start
        current_input = inp
        path = []
        while current and current in self._nodes:
            output = self._nodes[current].run(current_input)
            path.append(current)
            next_node = None
            for condition, target in self._edges.get(current, []):
                if condition(output):
                    next_node = target
                    break
            current_input = AgentInput(task=output.result, context=inp.context)
            current = next_node
        return AgentOutput(
            result=current_input.task,
            agent_name=self.name,
            metadata={"path": path},
        )
