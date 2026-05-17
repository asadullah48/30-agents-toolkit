from agents.ch09_software_dev.code_generation import CodeGenerationAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_code_gen_returns_result():
    mock = "```python\ndef hello():\n    return 'hello'\n```"
    agent = CodeGenerationAgent(llm=LLMClient(provider="mock", mock_response=mock))
    result = agent.run(AgentInput(task="Write a hello function"))
    assert result.success is True
    assert result.metadata["language"] == "python"


def test_code_gen_extracts_code_block():
    mock = "```python\nx = 42\n```"
    agent = CodeGenerationAgent(llm=LLMClient(provider="mock", mock_response=mock))
    result = agent.run(AgentInput(task="Set x to 42"))
    assert result.metadata["code"] == "x = 42"
