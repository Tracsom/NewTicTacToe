from NewTicTacToe.app import init_app
from .renderer import CLIRenderer
from .handlers import CLIHandlers
from .prompt import CLIPrompt

class CLIApp:
    """
    Main CLI application controller.

    Responsibilities:
    - initialize orchestrator
    - subscribe renderers to orchestrator events
    - run the main input loop
    - delegate input handling and event publishing to handlers
    """

    def __init__(self):
        self.orchestrator = init_app()

        self.renderer = CLIRenderer()
        self.handlers = CLIHandlers(self.orchestrator)
        self.prompt = CLIPrompt()

        self._subscribe_events()

    def _subscribe_events(self) -> None:
        self.orchestrator.subscribe("state_update", self.renderer.render_state)
        self.orchestrator.subscribe("failed", self.renderer.render_error)

    def run(self) -> None:
        """
        Main CLI loop.

        - Uses the last known state (from CLIRenderer) to build prompts
        - Delegates command handling to CLIHandlers
        - Exits cleanly when handlers indicate we're done (e.g. 'quit')
        """
        while True:
            state = self.renderer.last_state

            prompt_text = self.prompt.build_prompt(state)

            try:
                raw_cmd = input(prompt_text).strip()
            except (EOFError, KeyboardInterrupt):
                print("\nExiting game.")
                break

            should_continue = self.handlers.handle_command(raw_cmd, state)

            if not should_continue:
                break

def run_cli() -> None:
    """Public entrypoint for the CLI."""
    CLIApp().run()