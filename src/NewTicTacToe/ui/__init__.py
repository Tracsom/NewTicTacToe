"""
UI package: provides presentation layers for the application.

This package exposes two frontends:
    - run_cli: command-line interface
    - run_gui: graphical interface

The UI layer is intentionally decoupled from game logic.
It publishes events into the orchestrator and renders state updates.
"""

from .cli import run_cli
from .gui import run_gui

__all__ = ["run_cli", "run_gui"]