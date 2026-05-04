from typing import List, Dict, Any

class ContextManager:
    """
    Short-term memory manager to maintain the thread of context
    in long refactoring sessions.
    """
    def __init__(self, max_history: int = 10):
        self.history: List[Dict[str, Any]] = []
        self.max_history = max_history

    def add_message(self, role: str, content: str):
        """Adds a message to the memory history."""
        self.history.append({"role": role, "content": content})
        if len(self.history) > self.max_history:
            self.history.pop(0)

    def get_context(self) -> List[Dict[str, Any]]:
        """Returns the current short-term memory."""
        return self.history

    def clear(self):
        """Clears the context memory."""
        self.history = []
