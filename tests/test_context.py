from agent.context.context import AgentContext
from agent.protocol.message import Observation, ToolCall


def test_context_contains_initial_user_input() -> None:
    context = AgentContext("What is 2 + 2?")

    assert context.get_user_input() == "What is 2 + 2?"

def test_context_can_add_messages() -> None:
    context = AgentContext("What is 2 + 2?")
    tool_call = ToolCall(
        tool="calculator",
        arguments={"expression" : "2+2"}
    )

    context.add(tool_call)
    observation = Observation(tool = "calculator", content= "Observation: 4")
    context.add(observation)

    assert context.get_history() == [tool_call, observation]


def test_context_preserves_message_order() -> None:
    context = AgentContext("Calculate something.")

    tool_call = ToolCall(
        tool="calculator",
        arguments={"expression" : "2+2"}
    )
    context.add(tool_call)
    observation = Observation(tool = "calculator", content= "4")
    context.add(observation)

    tool_call1 = ToolCall(
        tool="calculator",
        arguments={"expression" : "5*2"}
    )
    context.add(tool_call1)
    observation1 = Observation(tool = "calculator", content= "10")
    context.add(observation1)

    assert context.get_history() == [tool_call, observation, tool_call1, observation1]