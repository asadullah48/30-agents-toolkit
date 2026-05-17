from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a scientific research agent. Structure your response as:
HYPOTHESIS: <testable hypothesis>
METHOD: <experimental approach>
EXPECTED_RESULTS: <predicted outcomes>
CONCLUSION: <interpretation>"""


class ScientificResearchAgent(BaseAgent):
    name = "ScientificResearchAgent"
    description = "Structures scientific inquiries as hypothesis/method/conclusion"

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": inp.task}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"research_topic": inp.task},
        )
