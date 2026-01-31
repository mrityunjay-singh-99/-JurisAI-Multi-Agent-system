from typing import List


class LongTermMemory:
    """
    Interface for long-term memory.
    Can later be implemented using FAISS, Redis, or Vector DBs.
    """

    def store(self, text: str, metadata: dict = None):
        """
        Store long-term knowledge.
        """
        # Placeholder for future implementation
        pass

    def search(self, query: str, top_k: int = 5) -> List[str]:
        """
        Search relevant knowledge.
        """
        # Placeholder for future implementation
        return []
