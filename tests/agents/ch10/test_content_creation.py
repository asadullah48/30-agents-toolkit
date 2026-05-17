from agents.ch10_conversational.content_creation import ContentCreationAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_content_creation_uses_context():
    agent = ContentCreationAgent(llm=LLMClient(provider="mock", mock_response="Great article!"))
    result = agent.run(AgentInput(
        task="Write about AI",
        context={"tone": "casual", "format": "blog post", "length": "short"}
    ))
    assert result.success is True
    assert result.metadata["tone"] == "casual"
    assert result.metadata["format"] == "blog post"
