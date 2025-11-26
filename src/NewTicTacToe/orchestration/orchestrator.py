from typing import Dict, Callable, List
from .event import Event

class Orchestrator:
    """
    Lightweight pub/sub orchestrator for routing Event objects to subscribers.

    Features:
        - Subscribe/unsubscribe to specific event types
        - Wildcard '*' subscribers receieve all events
        - Exceptions in subscribe are routed a failed 'failed' events
        - Infinite recursion on failed events is prevented
    """

    def __init__(self):
        self._subscribers: Dict[str, List[Callable[[Event], None]]] = {}

    def subscribe(self, event_type: str, callback: Callable[[Event], None]) -> None:
        """Register a callback for a given event type."""
        if not isinstance(event_type, str):
            raise TypeError("event_type must be a string")
        if not callable(callback):
            raise TypeError("callback must be callable")
        self._subscribers.setdefault(event_type, []).append(callback)

    def unsubscribe(self, event_type: str, callback) -> None:
        """Remove a callback from a given event type."""
        if not callable(callback):
            raise TypeError("callback must be callable")
        if event_type in self._subscribers:
            self._subscribers[event_type] = [
                cb for cb in self._subscribers[event_type] if cb != callback
            ]
            if not self._subscribers[event_type]:
                del self._subscribers[event_type]

    def unsubscribe_all(self, event_type: str) -> None:
        """Remove all subscribers for a given event type."""
        self._subscribers.pop(event_type, None)

    def clear(self) -> None:
        """Remove all subscribers for all event types."""
        self._subscribers.clear()

    def publish(self, event: Event) -> None:
        """Publish an event to all subscribers of its type."""
        subscribers = self._subscribers.get(event.type, [])
        wildcard = self._subscribers.get("*", [])

        for cb in subscribers + wildcard:
            try:
                cb(event)
            except Exception as e:
                if event.type == "failed":
                    continue

                self.publish(Event.from_error(
                    error=e,
                    event_type=event.type,
                    payload=event.payload,
                    subscriber=repr(cb)
                ))

    def list_subscribers(self) -> Dict[str, List[str]]:
        return {
            etype: [
                getattr(cb, "__name__", repr(cb))
                for cb in cbs
            ] 
            for etype, cbs in self._subscribers.items()
        }