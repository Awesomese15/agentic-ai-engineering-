from agent.agent import Agent
from agent.protocol.message import ToolCall
import pytest


class FakeLLM:
    def __init__(self, resposens : list[str]) -> None:
        self._responses = iter(resposens)
        self._prompts: list[str] = []
    
    def generate(self, prompt: str):
        self._prompts.append(prompt)
        return next(self._responses)


class FakeExecutor:

    def __init__(self, result: object) -> None:
        self._result = result
        self._tool_calls : list[ToolCall]=[]
    
    def execute(self, tool_call):
        self._tool_calls.append(tool_call)
        return self._result

    
def test_direct_final_answer_terminates_immediately() -> None:
    llm = FakeLLM([
        '{"type": "final_answer", "answer": "4"}'
    ])

    executor = FakeExecutor(result=4)

    agent = Agent(
        llm=llm,
        executor=executor
    )

    result = agent.run("What is 2 + 2?")

    assert result == "4"
    assert llm._prompts == ["What is 2 + 2?"]
    assert executor._tool_calls == []

def test_tool_call_executes_correct_tool() -> None:
    llm = FakeLLM([
        '{"type": "tool_call", "tool": "calculator", "arguments": {"expression": "2 + 2"}}',
        '{"type": "final_answer", "answer": "4"}',
    ])

    executor = FakeExecutor(result=4)

    agent = Agent(
        llm=llm,
        executor=executor
    )

    result = agent.run("What is 2 + 2?")

    assert result == "4"
    assert len(executor._tool_calls) == 1
    assert executor._tool_calls[0].tool == "calculator"
    assert executor._tool_calls[0].arguments == {
        "expression": "2 + 2"
    }

def test_observation_is_included_in_next_llm_context() -> None:
    llm = FakeLLM([
        '{"type": "tool_call", "tool": "calculator", "arguments": {"expression": "2 + 2"}}',
        '{"type": "final_answer", "answer": "4"}',
    ])

    executor = FakeExecutor(result=4)

    agent = Agent(
        llm=llm,
        executor=executor
    )

    result = agent.run("What is 2 + 2?")

    assert result == "4"

    assert len(llm._prompts) == 2

    assert llm._prompts[0] == "What is 2 + 2?"

    assert "Observation from tool calculator" in llm._prompts[1]
    assert "4" in llm._prompts[1]    


def test_llm_can_return_final_answer_after_observation() -> None:
    llm = FakeLLM([
        '{"type": "tool_call", "tool": "calculator", "arguments": {"expression": "1 + 1"}}',
        '{"type": "final_answer", "answer": "The answer is 2."}',
    ])

    executor = FakeExecutor(result=2)

    agent = Agent(
        llm=llm,
        executor=executor
    )

    result = agent.run("What is 1 + 1?")

    assert result == "The answer is 2."

def test_multiple_tool_calls_across_iterations_work_correctly() -> None:
    llm = FakeLLM([
        '{"type": "tool_call", "tool": "calculator", "arguments": {"expression": "2 + 2"}}',
        '{"type": "tool_call", "tool": "calculator", "arguments": {"expression": "4 * 3"}}',
        '{"type": "final_answer", "answer": "12"}',
    ])

    executor = FakeExecutor(result=4)

    agent = Agent(
        llm=llm,
        executor=executor,
        max_iterations=3
    )

    result = agent.run("Calculate the result in multiple steps.")

    assert result == "12"

    assert len(executor._tool_calls) == 2

    assert executor._tool_calls[0].tool == "calculator"
    assert executor._tool_calls[0].arguments == {
        "expression": "2 + 2"
    }

    assert executor._tool_calls[1].tool == "calculator"
    assert executor._tool_calls[1].arguments == {
        "expression": "4 * 3"
    }

    assert len(llm._prompts) == 3

def test_agent_stops_when_max_iterations_is_reached() -> None:
    llm = FakeLLM([
        '{"type": "tool_call", "tool": "calculator", "arguments": {"expression": "1 + 1"}}',
        '{"type": "tool_call", "tool": "calculator", "arguments": {"expression": "2 + 2"}}',
    ])

    executor = FakeExecutor(result=2)

    agent = Agent(
        llm=llm,
        executor=executor,
        max_iterations=2
    )

    try:
        agent.run("Keep calculating.")
    except RuntimeError as exc:
        assert str(exc) == "Agent exceeded maximum iterations: 2"
    else:
        raise AssertionError(
            "Expected Agent.run() to raise RuntimeError"
        )

    assert len(llm._prompts) == 2
    assert len(executor._tool_calls) == 2
    
def test_max_iterations_failure_is_reported_correctly() -> None:
    llm = FakeLLM([
        '{"type": "tool_call", "tool": "calculator", "arguments": {"expression": "1 + 1"}}',
    ])

    executor = FakeExecutor(result=2)

    agent = Agent(
        llm=llm,
        executor=executor,
        max_iterations=1
    )

    with pytest.raises(
        RuntimeError,
        match="Agent exceeded maximum iterations: 1",
    ):
        agent.run("Keep calculating.")