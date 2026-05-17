from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput


class ContentCreationAgent(BaseAgent):
    name = "ContentCreationAgent"
    description = "Creates content with configurable tone, format, and length"

    def run(self, inp: AgentInput) -> AgentOutput:
        tone = inp.context.get("tone", "professional")
        format_ = inp.context.get("format", "article")
        length = inp.context.get("length", "medium")
        system = (
            f"You are a content creation expert. Write in a {tone} tone. "
            f"Format: {format_}. Length: {length}."
        )
        response = self.llm.complete(
            messages=[{"role": "user", "content": inp.task}],
            system=system,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"tone": tone, "format": format_, "length": length},
        )
