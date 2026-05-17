from abc import ABC, abstractmethod

from core.llm_client import LLMClient
from core.types import AgentInput, AgentOutput


class BaseAgent(ABC):
    name: str = "BaseAgent"
    description: str = ""

    def __init__(self, llm: LLMClient | None = None):
        self.llm = llm or LLMClient()

    @abstractmethod
    def run(self, inp: AgentInput) -> AgentOutput:
        """Execute the agent and return a structured result."""

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(provider={self.llm.provider})"
