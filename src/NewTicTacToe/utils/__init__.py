"""
Utils package providing cross-cutting event subscribers.

This package exposes two public callables:
    - logger:       Subscriber that logs events
    - persistence:  Subscriber that persists state snapshots

Both are designed to be attached to the Orchestrator as event handlers.
"""

from .logger import logger
from .persistence import persistence

__all__ = ["logger", "persistence"]