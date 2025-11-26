"""
App package: ties together models and orchestration into a runnable application.
Presentation (CLI/GUI) is handled separately in the ui package.
"""
from .core import init_app

__all__ = ["init_app"]