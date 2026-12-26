from agent.history.history import ExecutionHistory
from agent.protocol.message import Observation, ToolCall


class AgentContext:
    """Maintains the execution context of an agent."""

    def __init__(self, user_input: str) -> None:
        self._user_input = user_input
        #self._history: list[ToolCall | Observation] = [] 
        self._history = ExecutionHistory()

    def add(self, event: ToolCall | Observation) -> None:
        """Add a structured execution event to the context."""
        self._history.add(event)

    def get_history(self) -> list[ToolCall | Observation]:
        """Return a snapshot of the structured execution history."""
        return self._history.events()
    
    def get_user_input(self) -> str:
        """Return the original user input."""
        return self._user_input