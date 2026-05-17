from core.base_agent import BaseAgent
from core.memory import ShortTermMemory
from core.types import AgentInput, AgentOutput, Message, Role


class MemoryAugmentedAgent(BaseAgent):
    name = "MemoryAugmentedAgent"
    description = "Maintains conversation history across multiple turns"

    def __init__(self, llm=None, max_memory: int = 50):
        super().__init__(llm)
        self.memory = ShortTermMemory(max_messages=max_memory)

    def run(self, inp: AgentInput) -> AgentOutput:
        self.memory.add(Message(role=Role.USER, content=inp.task))
        response = self.llm.complete(messages=self.memory.to_dicts())
        self.memory.add(Message(role=Role.ASSISTANT, content=response))
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"memory_length": len(self.memory.get_all())},
        )

    def clear_memory(self) -> None:
        self.memory.clear()
