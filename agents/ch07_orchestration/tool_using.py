import json
import re
from core.base_agent import BaseAgent
from core.tools import ToolRegistry
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a tool-using agent. When you need to use a tool, respond with JSON:
{"tool": "<tool_name>", "arguments": {<args>}}
Otherwise respond with plain text."""


class ToolUsingAgent(BaseAgent):
    name = "ToolUsingAgent"
    description = "Parses JSON tool calls from LLM response and executes them"

    def __init__(self, llm=None, registry: ToolRegistry | None = None):
        super().__init__(llm)
        self.registry = registry or ToolRegistry()

    def run(self, inp: AgentInput) -> AgentOutput:
        response = self.llm.complete(
            messages=[{"role": "user", "content": inp.task}],
            system=SYSTEM_PROMPT,
        )
        tool_result = None
        try:
            match = re.search(r"\{.*\}", response, re.DOTALL)
            if match:
                call = json.loads(match.group())
                tool_result = self.registry.call(call["tool"], call.get("arguments", {}))
        except (json.JSONDecodeError, KeyError):
            pass
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"tool_result": tool_result.result if tool_result else None},
        )
