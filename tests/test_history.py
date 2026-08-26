from agent.history.history import ExecutionHistory


def test_history_is_empty_when_created() -> None:
    history = ExecutionHistory()

    assert history.events() == []


def test_history_adds_event() -> None:
    history = ExecutionHistory()
    event = "event-1"

    history.add(event)

    assert history.events() == [event]


def test_history_preserves_event_order() -> None:
    history = ExecutionHistory()

    event1 = "event-1"
    event2 = "event-2"
    event3 = "event-3"

    history.add(event1)
    history.add(event2)
    history.add(event3)

    assert history.events() == [event1, event2, event3]


def test_history_events_returns_snapshot() -> None:
    history = ExecutionHistory()
    event = "event-1"

    history.add(event)

    events = history.events()
    events.clear()

    assert history.events() == [event]