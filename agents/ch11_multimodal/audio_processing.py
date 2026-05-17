from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are an audio processing agent. Analyze the provided transcript and:
- Identify speakers if possible
- Extract key topics and sentiment
- Provide a structured summary"""


class AudioProcessingAgent(BaseAgent):
    name = "AudioProcessingAgent"
    description = "Processes audio transcripts and extracts insights"

    def run(self, inp: AgentInput) -> AgentOutput:
        transcript = inp.context.get("transcript", inp.task)
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Analyze this audio transcript:\n\n{transcript}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"transcript_length": len(transcript)},
        )
