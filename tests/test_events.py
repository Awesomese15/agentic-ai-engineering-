from agent.events.event import (
    FinalResponseEvent,
    LLMResponseEvent,
    ToolCallEvent,
    ToolObservationEvent,
)


def test_llm_response_event_stores_response() -> None:
    event = LLMResponseEvent(response="hello")

    assert event.response == "hello"


def test_tool_call_event_stores_tool_and_arguments() -> None:
    event = ToolCallEvent(
        tool="calculator",
        arguments={"expression": "2 + 2"},
    )

    assert event.tool == "calculator"
    assert event.arguments == {"expression": "2 + 2"}


def test_tool_observation_event_stores_tool_and_result() -> None:
    event = ToolObservationEvent(
        tool="calculator",
        result="4",
    )

    assert event.tool == "calculator"
    assert event.result == "4"


def test_final_response_event_stores_answer() -> None:
    event = FinalResponseEvent(answer="The answer is 4.")

    assert event.answer == "The answer is 4."