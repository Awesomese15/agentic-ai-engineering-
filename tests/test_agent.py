from agent.agent import Agent
from agent.protocol.message import ToolCall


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