"""Shared Pydantic v2 types used across the entire 31-agent toolkit.

All 31 agents import from this module — field names and defaults are canonical.
"""
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class Role(str, Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"


class Message(BaseModel):
    role: Role
    content: str


class AgentInput(BaseModel):
    task: str
    context: dict[str, Any] = Field(default_factory=dict)
    messages: list[Message] = Field(default_factory=list)


class AgentOutput(BaseModel):
    result: str
    success: bool = True
    agent_name: str
    metadata: dict[str, Any] = Field(default_factory=dict)
    error: str | None = None


class ToolCall(BaseModel):
    name: str
    arguments: dict[str, Any]


class ToolResult(BaseModel):
    tool_name: str
    result: Any
    success: bool = True
    error: str | None = None
