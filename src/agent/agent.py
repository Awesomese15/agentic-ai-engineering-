from agent.executor.tool_executor import ToolExecutor
from agent.llm.client import LLMClient
from agent.protocol.message import FinalAnswer, ToolCall
from agent.protocol.parser import parse_response
from agent.protocol.message import Observation


class Agent:
    """
    Coordinates the complete lifecycle of an AI agent.

    The Agent itself contains no business logic.
    It orchestrates interactions between the language model,
    parser, and tool executor.
    """

    def __init__(
        self,
        llm: LLMClient,
        executor: ToolExecutor,
        max_iterations: int = 5
    ) -> None:

        if (max_iterations <= 0):
            raise ValueError("Value must me greater than zero")
        self._llm = llm
        self._executor = executor
        self._max_iterations = max_iterations

    
    def run(self, user_input: str) -> str:
        """
        Execute a single agent interaction.

        The current implementation performs one LLM call,
        optionally executes one tool, and returns the result.

        A future version will evolve into the complete
        Think → Act → Observe loop.
        """
        context = user_input
        for _ in range(self._max_iterations):

            raw_response = self._llm.generate(context)
            message = parse_response(raw_response)

            if(isinstance(message, FinalAnswer)):
                return message.answer
            
            if(isinstance(message, ToolCall)):
                result = self._executor.execute(message)

                observation = Observation(
                    tool=message.tool,
                    content=str(result)
                )

                context = (
                    f"{context}\n"
                    f"Observation from tool {observation.tool}\n"
                    f"{observation.content}"
                )
                continue

        raise RuntimeError(
            f"Agent exceeded maximum iterations: {self._max_iterations}"
        )