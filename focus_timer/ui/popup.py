"""Non-modal reminder popup built with tkinter."""

import tkinter as tk


def create_root() -> tk.Tk:
    """Create a hidden root window that owns the tkinter event loop."""
    root = tk.Tk()
    root.withdraw()
    return root


def show(root: tk.Tk, message: str, on_yes=None, on_snooze=None) -> tk.Toplevel:
    """Show a non-modal reminder window with Yes and Snooze buttons."""
    win = tk.Toplevel(root)
    win.title("Focus Timer")
    win.attributes("-topmost", True)
    win.resizable(False, False)

    tk.Label(win, text=message, padx=24, pady=16, font=("", 12)).pack()

    buttons = tk.Frame(win)
    buttons.pack(pady=(0, 16))

    def _close_then(callback):
        if callback:
            callback()
        win.destroy()

    tk.Button(buttons, text="Yes", width=10, command=lambda: _close_then(on_yes)).pack(
        side="left", padx=6
    )
    tk.Button(
        buttons, text="Snooze", width=10, command=lambda: _close_then(on_snooze)
    ).pack(side="left", padx=6)

    win.update_idletasks()
    return win
