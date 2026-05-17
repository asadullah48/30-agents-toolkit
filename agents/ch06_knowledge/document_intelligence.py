from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a document intelligence agent. Analyze the provided document and extract
key insights, entities, topics, and a concise summary."""


class DocumentIntelligenceAgent(BaseAgent):
    name = "DocumentIntelligenceAgent"
    description = "Extracts insights, entities, and summaries from documents"

    def run(self, inp: AgentInput) -> AgentOutput:
        document = inp.context.get("document", inp.task)
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Analyze this document:\n\n{document}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"document_length": len(document)},
        )
