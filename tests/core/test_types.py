"""Tests for core/types.py shared Pydantic models."""
import pytest
from core.types import AgentInput, AgentOutput, Message, Role, ToolCall, ToolResult


def test_agent_input_requires_task():
    inp = AgentInput(task="summarize this doc")
    assert inp.task == "summarize this doc"
    assert inp.context == {}
    assert inp.messages == []


def test_agent_input_with_context_and_messages():
    msg = Message(role=Role.USER, content="hello")
    inp = AgentInput(task="do something", context={"key": "value"}, messages=[msg])
    assert inp.context == {"key": "value"}
    assert len(inp.messages) == 1
    assert inp.messages[0].role == Role.USER


def test_agent_output_has_result_and_metadata():
    out = AgentOutput(result="done", agent_name="TestAgent")
    assert out.result == "done"
    assert out.success is True
    assert out.agent_name == "TestAgent"
    assert out.metadata == {}
    assert out.error is None


def test_agent_output_failure():
    out = AgentOutput(result="", agent_name="TestAgent", success=False, error="something went wrong")
    assert out.success is False
    assert out.error == "something went wrong"


def test_message_role_enum():
    msg = Message(role=Role.USER, content="hello")
    assert msg.role == Role.USER
    assert msg.content == "hello"


def test_all_roles_exist():
    assert Role.SYSTEM == "system"
    assert Role.USER == "user"
    assert Role.ASSISTANT == "assistant"
    assert Role.TOOL == "tool"


def test_tool_call_model():
    tc = ToolCall(name="search", arguments={"query": "python"})
    assert tc.name == "search"
    assert tc.arguments == {"query": "python"}


def test_tool_result_success():
    tr = ToolResult(tool_name="search", result={"items": []})
    assert tr.tool_name == "search"
    assert tr.success is True
    assert tr.error is None


def test_tool_result_failure():
    tr = ToolResult(tool_name="search", result=None, success=False, error="timeout")
    assert tr.success is False
    assert tr.error == "timeout"
