from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

PERSONAS = [
    ("Analyst", "Analyze critically, focus on data and evidence."),
    ("Creative", "Think creatively and unconventionally."),
    ("Devil's Advocate", "Challenge assumptions and find weaknesses."),
]


class CollectiveIntelligenceAgent(BaseAgent):
    name = "CollectiveIntelligenceAgent"
    description = "Multi-agent debate to synthesis to consensus"

    def run(self, inp: AgentInput) -> AgentOutput:
        perspectives = []
        for persona_name, persona_desc in PERSONAS:
            response = self.llm.complete(
                messages=[{"role": "user", "content": inp.task}],
                system=f"You are the {persona_name}: {persona_desc}",
            )
            perspectives.append({"persona": persona_name, "view": response})
        debate_summary = "\n".join(f"{p['persona']}: {p['view'][:100]}" for p in perspectives)
        consensus = self.llm.complete(
            messages=[{"role": "user", "content": f"Synthesize these views into a consensus:\n{debate_summary}"}],
            system="You are a synthesis agent. Find common ground and the best elements from each view.",
        )
        return AgentOutput(
            result=consensus,
            agent_name=self.name,
            metadata={"perspectives": perspectives, "persona_count": len(PERSONAS)},
        )
