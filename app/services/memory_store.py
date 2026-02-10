from datetime import datetime, timezone


class MemoryStore:
    def __init__(self) -> None:
        self._history: list[dict] = []

    def store(self, diagnosis_id: str, report: dict) -> None:
        self._history.append(
            {
                "id": diagnosis_id,
                "report": report,
                "timestamp": datetime.now(tz=timezone.utc).isoformat(),
            }
        )

    def get(self, diagnosis_id: str) -> dict | None:
        for entry in reversed(self._history):
            if entry["id"] == diagnosis_id:
                return entry["report"]
        return None

    def list_recent(self, limit: int = 10) -> list[dict]:
        return list(reversed(self._history[-limit:]))

    def clear(self) -> None:
        self._history.clear()


memory_store = MemoryStore()
