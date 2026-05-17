from agents.ch16_embodied.embodied_intelligence import EmbodiedIntelligenceAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_embodied_agent_updates_state():
    agent = EmbodiedIntelligenceAgent(llm=LLMClient(provider="mock", mock_response="PERCEIVE: room\nPLAN: move\nACT: moved\nSTATE: new"))
    result = agent.run(AgentInput(
        task="Navigate to kitchen",
        context={"environment": {"location": "living_room", "objects": ["couch", "tv"]}}
    ))
    assert result.success is True
    assert agent.world_state.get("location") == "living_room"
