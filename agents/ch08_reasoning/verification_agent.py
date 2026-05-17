from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a verification agent. Check the claim using multiple criteria:
1. Logical consistency
2. Factual accuracy (based on your knowledge)
3. Evidence quality
Respond: VERDICT: PASS/FAIL/UNCERTAIN | CONFIDENCE: high/medium/low | REASONING: <explanation>"""


class VerificationAgent(BaseAgent):
    name = "VerificationAgent"
    description = "Runs a claim through multiple checks and returns pass/fail verdict"

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Verify this claim: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        verdict = "PASS" if "PASS" in response else ("FAIL" if "FAIL" in response else "UNCERTAIN")
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"verdict": verdict, "claim": inp.task},
        )
