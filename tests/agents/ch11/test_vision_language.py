import base64
from agents.ch11_multimodal.vision_language import VisionLanguageAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_vision_agent_no_image():
    agent = VisionLanguageAgent(llm=LLMClient(provider="mock", mock_response="I see a cat"))
    result = agent.run(AgentInput(
        task="What is in the image?",
        context={"image_description": "A cat sitting on a mat"}
    ))
    assert result.success is True
    assert result.metadata["has_image"] is False


def test_vision_agent_with_base64():
    fake_img = base64.b64encode(b"fake_image_data").decode()
    agent = VisionLanguageAgent(llm=LLMClient(provider="mock", mock_response="I see something"))
    result = agent.run(AgentInput(task="Describe", context={"image_base64": fake_img}))
    assert result.metadata["has_image"] is True
