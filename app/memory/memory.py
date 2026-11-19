import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class Memory:
    def __init__(self, file_path: str = "data/memory.json"):
        self.file_path = file_path

        directory = os.path.dirname(self.file_path)

        if directory:
            os.makedirs(directory, exist_ok=True)

        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w", encoding="utf-8") as file:
                json.dump([], file, indent=2)

    def _load(self) -> List[Dict]:
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save(self, memories: List[Dict]):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(memories, file, indent=2, ensure_ascii=False)

    def remember(
        self,
        content: str,
        memory_type: str = "conversation"
    ) -> Dict:

        memories = self._load()

        memory = {
            "id": len(memories) + 1,
            "type": memory_type,
            "content": content,
            "timestamp": datetime.now().isoformat()
        }

        memories.append(memory)

        self._save(memories)

        return memory

    def get_all(self) -> List[Dict]:
        return self._load()

    def search(
        self,
        query: str,
        limit: int = 5
    ) -> List[Dict]:

        memories = self._load()

        query_words = set(
            query.lower().split()
        )

        scored = []

        for memory in memories:

            content = memory.get(
                "content",
                ""
            ).lower()

            content_words = set(content.split())

            score = len(
                query_words.intersection(content_words)
            )

            if score > 0:
                scored.append(
                    (score, memory)
                )

        scored.sort(
            key=lambda x: x[0],
            reverse=True
        )

        return [
            memory
            for _, memory in scored[:limit]
        ]

    def clear(self):
        self._save([])