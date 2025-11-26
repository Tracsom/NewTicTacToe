from tkinter import Tk, Button
from NewTicTacToe.app import init_app
from .board_view import BoardView
from .handlers import GUIHandlers
from .renderer import GUIRenderers

class GUIApp:
    """
    Main GUI application controller.

    Responsibilities:
    - initialize Tk root
    - initialize orchestrator and game
    - build views
    - wire handlers and renderers
    - run mainloop
    """

    def __init__(self):
        self.orchestrator = init_app()

        self.root = Tk()
        self.root.title("Tic-Tac-Toe")
        
        self.board_view = BoardView(self.root)
        self.handlers = GUIHandlers(self.orchestrator)
        self.renderers = GUIRenderers(self.board_view, self.handlers)

        self._build_ui()
        self._subscribe_events()

    def _build_ui(self) -> None:
        self.board_view.build(self._on_click)

        reset_button = Button(self.root, text="Reset", command=self._on_reset)
        reset_button.grid(row=3, column=1)

    def _subscribe_events(self) -> None:
        self.orchestrator.subscribe("state_update", self.renderers.render_state)
        self.orchestrator.subscribe("failed", self.renderers.render_error)

    def _on_click(self, row: int, col: int) -> None:
        self.handlers.on_click(row, col)

    def _on_reset(self) -> None:
        self.handlers.on_reset()

    def run(self):
        self.root.mainloop()

def run_gui():
    GUIApp().run()