from agents.ch11_multimodal.audio_processing import AudioProcessingAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_audio_agent_processes_transcript():
    agent = AudioProcessingAgent(llm=LLMClient(provider="mock", mock_response="Topics: AI, future"))
    result = agent.run(AgentInput(
        task="Summarize this meeting",
        context={"transcript": "Speaker A: Let's discuss AI. Speaker B: Great idea."}
    ))
    assert result.success is True
    assert result.metadata["transcript_length"] > 0
