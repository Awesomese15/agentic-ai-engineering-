from dataclasses import dataclass


@dataclass
class LLMResponseEvent:
    response: str

@dataclass
class ToolCallEvent:
    tool: str
    arguments: dict

@dataclass
class ToolObservationEvent:
    tool: str
    result: str

@dataclass
class FinalResponseEvent:
    answer: str