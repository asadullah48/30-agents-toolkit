from core.tools import ToolRegistry


def test_register_and_call_tool():
    registry = ToolRegistry()

    @registry.register
    def add(a: int, b: int) -> int:
        """Adds two numbers."""
        return a + b

    result = registry.call("add", {"a": 2, "b": 3})
    assert result.result == 5
    assert result.success is True


def test_unknown_tool_returns_error():
    registry = ToolRegistry()
    result = registry.call("nonexistent", {})
    assert result.success is False
    assert "not found" in result.error.lower()


def test_registry_lists_tools():
    registry = ToolRegistry()

    @registry.register
    def greet(name: str) -> str:
        """Says hello."""
        return f"Hello {name}"

    tools = registry.list_tools()
    assert any(t["name"] == "greet" for t in tools)
