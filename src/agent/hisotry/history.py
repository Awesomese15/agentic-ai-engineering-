class ExecutionHistory:
    def __init__(self):
        self._events = []

    def add(self, event):
        self._events.append(event)

    def events(self):
        return list(self._events)