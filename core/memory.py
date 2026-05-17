from collections import deque

import chromadb

from core.types import Message


class ShortTermMemory:
    def __init__(self, max_messages: int = 100):
        self._messages: deque[Message] = deque(maxlen=max_messages)

    def add(self, message: Message) -> None:
        self._messages.append(message)

    def get_all(self) -> list[Message]:
        return list(self._messages)

    def to_dicts(self) -> list[dict]:
        return [{"role": m.role.value, "content": m.content} for m in self._messages]

    def clear(self) -> None:
        self._messages.clear()


class LongTermMemory:
    def __init__(self, collection_name: str = "agent_memory", persist_dir: str = ".chroma"):
        if persist_dir == ":memory:":
            self._client = chromadb.EphemeralClient()
        else:
            self._client = chromadb.PersistentClient(path=persist_dir)
        self._collection = self._client.get_or_create_collection(collection_name)
        self._counter = 0

    def store(self, text: str, metadata: dict | None = None) -> None:
        self._counter += 1
        add_kwargs: dict = {
            "documents": [text],
            "ids": [f"doc_{self._counter}"],
        }
        if metadata:
            add_kwargs["metadatas"] = [metadata]
        self._collection.add(**add_kwargs)

    def search(self, query: str, n_results: int = 5) -> list[dict]:
        results = self._collection.query(query_texts=[query], n_results=n_results)
        return [
            {"text": doc, "metadata": meta}
            for doc, meta in zip(results["documents"][0], results["metadatas"][0])
        ]
