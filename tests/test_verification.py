from app.services.memory_store import MemoryStore


def test_memory_store_and_retrieve():
    store = MemoryStore()
    report = {"log_analysis": {"summary": "test"}}
    store.store("diag-1", report)
    result = store.get("diag-1")
    assert result == report


def test_memory_store_not_found():
    store = MemoryStore()
    result = store.get("nonexistent")
    assert result is None


def test_memory_store_list_recent():
    store = MemoryStore()
    for i in range(15):
        store.store(f"diag-{i}", {"index": i})
    recent = store.list_recent(5)
    assert len(recent) == 5
    assert recent[0]["report"]["index"] == 14


def test_memory_store_clear():
    store = MemoryStore()
    store.store("diag-1", {"test": True})
    store.clear()
    assert store.get("diag-1") is None
    assert store.list_recent() == []


def test_memory_store_list_recent_default():
    store = MemoryStore()
    for i in range(3):
        store.store(f"diag-{i}", {"index": i})
    recent = store.list_recent()
    assert len(recent) == 3


def test_memory_store_duplicate_ids():
    store = MemoryStore()
    store.store("diag-1", {"version": 1})
    store.store("diag-1", {"version": 2})
    result = store.get("diag-1")
    assert result["version"] == 2
