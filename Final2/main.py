import tkinter as tk
from gui import VotingApp


def main() -> None:
    """
    Launch the voting application GUI.
    """
    root = tk.Tk()
    app = VotingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()