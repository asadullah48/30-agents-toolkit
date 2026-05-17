from core.base_agent import BaseAgent
from core.memory import LongTermMemory
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a recommendation agent. Use the user preferences provided to
give personalized, relevant recommendations with clear reasoning."""


class RecommendationAgent(BaseAgent):
    name = "RecommendationAgent"
    description = "Provides personalized recommendations using long-term preference memory"

    def __init__(self, llm=None, persist_dir: str = ":memory:"):
        super().__init__(llm)
        self.preferences = LongTermMemory(collection_name="preferences", persist_dir=persist_dir)

    def record_preference(self, preference: str) -> None:
        self.preferences.store(preference)

    def run(self, inp: AgentInput) -> AgentOutput:
        prefs = self.preferences.search(inp.task, n_results=5)
        pref_text = "\n".join(p["text"] for p in prefs) if prefs else "No preferences recorded."
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"User preferences:\n{pref_text}\n\nRequest: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"preferences_used": len(prefs)},
        )
