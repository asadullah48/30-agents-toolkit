from agents.ch16_embodied.domain_transforming import DomainTransformingAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_domain_transform_tracks_domains():
    agent = DomainTransformingAgent(llm=LLMClient(provider="mock", mock_response="TRANSFERRED_SOLUTION: use versioning like git"))
    result = agent.run(AgentInput(
        task="How to handle configuration drift?",
        context={"source_domain": "software engineering", "target_domain": "infrastructure"}
    ))
    assert result.success is True
    assert result.metadata["source_domain"] == "software engineering"
    assert result.metadata["target_domain"] == "infrastructure"
