from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a ReAct problem-solving agent.
Use this loop: THINK: <reasoning> | ACT: <action> | OBSERVE: <result>
Repeat until you reach a SOLUTION: <final answer>"""


class GeneralProblemSolver(BaseAgent):
    name = "GeneralProblemSolver"
    description = "ReAct loop: Think to Act to Observe to repeat until solved"

    def __init__(self, llm=None, max_iterations: int = 5):
        super().__init__(llm)
        self.max_iterations = max_iterations

    def run(self, inp: AgentInput) -> AgentOutput:
        messages = [{"role": "user", "content": f"Solve: {inp.task}"}]
        iterations = []
        for _ in range(self.max_iterations):
            response = self.llm.complete(messages=messages, system=SYSTEM_PROMPT)
            iterations.append(response)
            messages.append({"role": "assistant", "content": response})
            if "SOLUTION:" in response:
                break
            messages.append({"role": "user", "content": "Continue reasoning."})
        return AgentOutput(
            result=iterations[-1] if iterations else "",
            agent_name=self.name,
            metadata={"iterations": len(iterations), "steps": iterations},
        )
