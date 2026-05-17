from agents.ch07_orchestration.tool_using import ToolUsingAgent
from core.llm_client import LLMClient
from core.tools import ToolRegistry
from core.types import AgentInput


def test_tool_using_agent_plain_response():
    agent = ToolUsingAgent(llm=LLMClient(provider="mock", mock_response="Just a plain answer"))
    result = agent.run(AgentInput(task="Answer a question"))
    assert result.success is True
    assert result.metadata["tool_result"] is None


def test_tool_using_agent_calls_tool():
    registry = ToolRegistry()

    @registry.register
    def double(x: int) -> int:
        """Doubles a number."""
        return x * 2

    mock_resp = '{"tool": "double", "arguments": {"x": 5}}'
    agent = ToolUsingAgent(llm=LLMClient(provider="mock", mock_response=mock_resp), registry=registry)
    result = agent.run(AgentInput(task="Double 5"))
    assert result.metadata["tool_result"] == 10
