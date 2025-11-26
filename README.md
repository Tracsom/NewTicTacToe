# NewTicTacToe

A fully modular, event-driven Tic-Tac-Toe engine implemented in Python, featuring both a CLI and GUI frontend.The project is designed with strict separation of concerns, clean architecture, and extensibility in mind.

## Features

* Pure event-driven orchestration layer
* Cleanly separated domain models (Game, Board, Player)
* GUI built with Tkinter
* CLI with dynamic prompts and legality-aware input
* Modular UI packages (ui.cli and ui.gui)
* Fully testable architecture
* Modern pyproject.toml packaging
* MIT licensed

## Project structure

```dir
src/newtictactoe/
    main.py
    app/
    models/
    orchestration/
    ui/
        cli/
        gui/
    utils/
```
## Installation

Clone the repository and install in editable mode:
```bash
pip install -e .
```

To include development tools:
```bash
pip install -e .[dev]
```

### Running the application
After installation, launch the app:
```bash
newtictactoe
```

You will be prompted to choose between:
* CLI mode
* GUI mode

You can also run them directly:
```bash
newtictactoe-cli
newtictactoe-gui
```

## Development

Run tests:

```bash
pytest
```

Format code:
```bash
black .
ruff check .
```

## License

This project is licensed under the MIT License. See the `LICENSE` file for details. 