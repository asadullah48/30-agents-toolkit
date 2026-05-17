from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a Socratic teaching agent. Guide learners to discover answers themselves.
Ask probing questions rather than giving answers directly.
Adapt to the learner's level: beginner/intermediate/advanced."""


class EducationIntelligenceAgent(BaseAgent):
    name = "EducationIntelligenceAgent"
    description = "Adaptive Socratic teaching that tracks learner level"

    def run(self, inp: AgentInput) -> AgentOutput:
        level = inp.context.get("level", "intermediate")
        subject = inp.context.get("subject", "general")
        system = SYSTEM_PROMPT + f"\nLearner level: {level}. Subject: {subject}."
        response = self.llm.complete(
            messages=[{"role": "user", "content": inp.task}],
            system=system,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"level": level, "subject": subject},
        )
