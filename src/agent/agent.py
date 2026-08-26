from agent.context.context import AgentContext
from agent.executor.tool_executor import ToolExecutor
from agent.llm.client import LLMClient
from agent.protocol.message import FinalAnswer, ToolCall
from agent.protocol.parser import parse_response
from agent.protocol.message import Observation
import json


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

        The current implementation performs LLM calls in loop - for the
        maximum iteration set

        A future version will evolve into the complete
        Think → Act → Observe loop.
        """
        context = AgentContext(user_input)
        for _ in range(self._max_iterations):

            llm_context = self._build_llm_context(context)
            raw_response = self._llm.generate(llm_context)
            message = parse_response(raw_response)

            if(isinstance(message, FinalAnswer)):
                return message.answer
            
            if(isinstance(message, ToolCall)):
                
                '''Adding tool call to context '''
                context.add(message)
                
                result = self._executor.execute(message)

                observation = Observation(
                    tool=message.tool,
                    content=str(result)
                )

                context.add(observation)
                continue

        raise RuntimeError(
            f"Agent exceeded maximum iterations: {self._max_iterations}"
        )

    def _build_llm_context(self, context: AgentContext) -> str :
        """Build the textual context sent to the language model."""
        llm_message = context.get_user_input()
        for event in context.get_history():
            if isinstance(event, ToolCall):
                llm_message += (f"\nToolCall:\n"
                            f"\nTool:{event.tool}/n"
                            f"Arguments:{json.dumps(event.arguments)}")

            elif isinstance(event, Observation):
                llm_message += (
                f"\nObservation from tool {event.tool}\n"
                f"{event.content}"
            )
        return llm_message

