"""
Orchestration package providing a lightweight pub/sub event system.

Public API:
    Event           - Immutable event object with type and payload.
    Orchestrator    - Pub/Sub manager that routes events to subscribers.
"""

from .event import Event
from .orchestrator import Orchestrator

__all__ = ["Event", "Orchestrator"]