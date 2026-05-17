from core.base_agent import BaseAgent
from core.memory import ShortTermMemory
from core.types import AgentInput, AgentOutput, Message, Role

DEFAULT_PERSONA = "You are a helpful, friendly assistant. Keep responses concise and clear."


class ConversationalAgent(BaseAgent):
    name = "ConversationalAgent"
    description = "Multi-turn conversational agent with persona and memory"

    def __init__(self, llm=None, persona: str = DEFAULT_PERSONA, max_memory: int = 20):
        super().__init__(llm)
        self.persona = persona
        self.memory = ShortTermMemory(max_messages=max_memory)

    def run(self, inp: AgentInput) -> AgentOutput:
        self.memory.add(Message(role=Role.USER, content=inp.task))
        response = self.llm.complete(
            messages=self.memory.to_dicts(),
            system=self.persona,
        )
        self.memory.add(Message(role=Role.ASSISTANT, content=response))
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"turn": len(self.memory.get_all()) // 2},
        )

    def reset(self) -> None:
        self.memory.clear()
