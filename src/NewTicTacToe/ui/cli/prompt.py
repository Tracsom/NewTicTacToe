from typing import Any, Dict, Optional

class CLIPrompt:
    """
    Builds dynamic CLI prompts based on the current game state.

    Responsibilities:
    - Inspect available_actions
    - Construct a context-aware prompt string
    - Keep CLIApp clean and free of formatting logic
    """

    def build_prompt(self, state: Optional[Dict[str, Any]]) -> str:
        """
        Build a prompt string based on the current state.

        If no state is available yet (before the first state_update),
        default to a simple prompt.
        """
        if state is None:
            return "Enter command (reset/quit): "
        
        actions = state.get("available_actions", {})
        options = []

        if actions.get("can_place"):
            options.append("place")

        if actions.get("can_move"):
            options.append("move")

        options.extend(["reset", "quit"])

        joined = "/".join(options)
        return f"Enter command ({joined}): "