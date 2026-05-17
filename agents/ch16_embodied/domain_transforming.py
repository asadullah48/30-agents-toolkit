from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a domain transformation agent. Transfer knowledge and patterns
from one domain to solve problems in another domain.
Structure: SOURCE_DOMAIN: | TARGET_DOMAIN: | ANALOGIES: | TRANSFERRED_SOLUTION:"""


class DomainTransformingAgent(BaseAgent):
    name = "DomainTransformingAgent"
    description = "Cross-domain knowledge transfer for solving novel problems"

    def run(self, inp: AgentInput) -> AgentOutput:
        source = inp.context.get("source_domain", "general")
        target = inp.context.get("target_domain", "general")
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Source domain: {source}\nTarget domain: {target}\nProblem: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"source_domain": source, "target_domain": target},
        )
