from core.memory import LongTermMemory, ShortTermMemory
from core.types import Message, Role


def test_short_term_stores_and_retrieves():
    mem = ShortTermMemory(max_messages=3)
    mem.add(Message(role=Role.USER, content="hello"))
    mem.add(Message(role=Role.ASSISTANT, content="hi"))
    assert len(mem.get_all()) == 2


def test_short_term_respects_max():
    mem = ShortTermMemory(max_messages=2)
    for i in range(5):
        mem.add(Message(role=Role.USER, content=f"msg {i}"))
    assert len(mem.get_all()) == 2


def test_short_term_clear():
    mem = ShortTermMemory()
    mem.add(Message(role=Role.USER, content="test"))
    mem.clear()
    assert len(mem.get_all()) == 0


def test_long_term_stores_and_searches():
    mem = LongTermMemory(collection_name="test_col", persist_dir=":memory:")
    mem.store("Python is great for AI", metadata={"topic": "python"})
    results = mem.search("AI programming language", n_results=1)
    assert len(results) >= 1
