def main():
    from NewTicTacToe.ui import run_cli, run_gui

    choice = input("Choose interface:\n1. CLI\n2. GUI").strip()

    if choice == "1":
        run_cli()
    elif choice == "2":
        run_gui()
    else:
        print("Invalid choice. Exiting.")