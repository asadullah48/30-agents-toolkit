from agents.ch15_education.education_intelligence import EducationIntelligenceAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_education_agent_adapts_to_level():
    agent = EducationIntelligenceAgent(llm=LLMClient(provider="mock", mock_response="What do you already know?"))
    result = agent.run(AgentInput(
        task="Explain recursion",
        context={"level": "beginner", "subject": "programming"}
    ))
    assert result.success is True
    assert result.metadata["level"] == "beginner"
    assert result.metadata["subject"] == "programming"
