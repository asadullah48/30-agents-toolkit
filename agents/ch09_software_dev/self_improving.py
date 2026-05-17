from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

CRITIQUE_PROMPT = """Review this response and identify specific improvements:
- Clarity, completeness, accuracy
- Missing edge cases or caveats
Format: ISSUES: <list> | IMPROVEMENTS: <suggestions>"""


class SelfImprovingAgent(BaseAgent):
    name = "SelfImprovingAgent"
    description = "Critiques its own output then produces a revised, improved version"

    def run(self, inp: AgentInput) -> AgentOutput:
        first_response = self.llm.complete(
            messages=[{"role": "user", "content": inp.task}]
        )
        critique = self.llm.complete(
            messages=[
                {"role": "user", "content": inp.task},
                {"role": "assistant", "content": first_response},
                {"role": "user", "content": f"Critique this response:\n{first_response}"},
            ],
            system=CRITIQUE_PROMPT,
        )
        revised = self.llm.complete(
            messages=[
                {"role": "user", "content": inp.task},
                {"role": "assistant", "content": first_response},
                {"role": "user", "content": f"Critique: {critique}. Now provide an improved response."},
            ]
        )
        return AgentOutput(
            result=revised,
            agent_name=self.name,
            metadata={"first_draft": first_response, "critique": critique},
        )
