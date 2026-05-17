from core.base_agent import BaseAgent
from core.memory import LongTermMemory
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a knowledge retrieval agent. Answer using the provided context.
If context does not contain the answer, say so clearly."""


class KnowledgeRetrievalAgent(BaseAgent):
    name = "KnowledgeRetrievalAgent"
    description = "Answers questions using a ChromaDB vector store (RAG)"

    def __init__(self, llm=None, persist_dir: str = ":memory:"):
        super().__init__(llm)
        self.kb = LongTermMemory(collection_name="knowledge", persist_dir=persist_dir)

    def ingest(self, text: str, metadata: dict | None = None) -> None:
        self.kb.store(text, metadata)

    def run(self, inp: AgentInput) -> AgentOutput:
        docs = self.kb.search(inp.task, n_results=3)
        context = "\n".join(d["text"] for d in docs) if docs else "No relevant context found."
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Context:\n{context}\n\nQuestion: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"retrieved_docs": docs, "doc_count": len(docs)},
        )
