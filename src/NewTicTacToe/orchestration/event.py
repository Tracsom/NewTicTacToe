from typing import Dict, Any, TypedDict, Optional
from dataclasses import dataclass, field

class EventPayload(TypedDict, total=False):
    """
    Strongly-typed structure for event payloads.
    Additional keys may be added by specific event types.
    """
    reason: str
    error_type: str
    event: str
    payload: Dict[str, Any]
    subscriber: str

@dataclass(frozen=True)
class Event:
    """
    Immutable event object used throughout the application.

    Attributes:
        type: A string identifying the event category.
        payload: A dictionary containing event-specific data.
    """
    type: str
    payload: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        # Validate event type
        if not isinstance(self.type, str):
            raise TypeError("Event type must be a string")

        # Validate payload
        if not isinstance(self.payload, dict):
            raise TypeError("Event payload must be a dictionary")
        
    def __repr__(self) -> str:
        return f"Event(type={self.type!r}, payload={self.payload!r})"
    
    @staticmethod
    def from_error(
        error: Exception,
        event_type: str,
        payload: Optional[Dict[str, Any]] = None,
        subscriber: Optional[str] = None
    ) -> "Event":
        """
        Create a standardized 'failed' event from an exception.
        """
        return Event(
            "failed",
            {
                "reason": str(error),
                "error_type": type(error).__name__,
                "event": event_type,
                "payload": payload or {},
                "subscriber": subscriber or ""
            }
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the event to a serializable dictionary.
        Useful for logging, persistence, or debugging.
        """
        return {
            "type": self.type,
            "payload": self.payload
        }