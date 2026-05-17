from typing import Any, Callable

from core.types import ToolResult


class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, Callable] = {}

    def register(self, fn: Callable) -> Callable:
        self._tools[fn.__name__] = fn
        return fn

    def call(self, name: str, arguments: dict[str, Any]) -> ToolResult:
        if name not in self._tools:
            return ToolResult(
                tool_name=name,
                result=None,
                success=False,
                error=f"Tool '{name}' not found",
            )
        try:
            result = self._tools[name](**arguments)
            return ToolResult(tool_name=name, result=result, success=True)
        except Exception as e:
            return ToolResult(tool_name=name, result=None, success=False, error=str(e))

    def list_tools(self) -> list[dict]:
        return [
            {"name": name, "description": (fn.__doc__ or "").strip()}
            for name, fn in self._tools.items()
        ]
