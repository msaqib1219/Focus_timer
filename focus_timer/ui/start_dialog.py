"""Start dialog: collect task and interval when not provided via CLI flags."""

import tkinter as tk
from tkinter import messagebox

from focus_timer.config import DEFAULT_INTERVAL_MINUTES, parse_interval


def prompt() -> tuple[str | None, int] | None:
    """Show a modal start dialog.

    Returns (task, interval_seconds) on OK, or None if the user cancels.
    """
    root = tk.Tk()
    root.title("Start a Focus Session")
    root.resizable(False, False)

    tk.Label(root, text="Task to stay focused on:").grid(row=0, column=0, sticky="w", padx=12, pady=(12, 2))
    task_var = tk.StringVar()
    tk.Entry(root, textvariable=task_var, width=32).grid(row=1, column=0, padx=12)

    tk.Label(root, text="Reminder interval (minutes):").grid(row=2, column=0, sticky="w", padx=12, pady=(10, 2))
    interval_var = tk.StringVar(value=str(DEFAULT_INTERVAL_MINUTES))
    tk.Entry(root, textvariable=interval_var, width=32).grid(row=3, column=0, padx=12)

    result: dict = {}

    def on_ok():
        try:
            seconds = parse_interval(interval_var.get())
        except ValueError as exc:
            messagebox.showerror("Invalid interval", str(exc))
            return
        result["value"] = (task_var.get() or None, seconds)
        root.destroy()

    def on_cancel():
        root.destroy()

    buttons = tk.Frame(root)
    buttons.grid(row=4, column=0, pady=12)
    tk.Button(buttons, text="Start", width=10, command=on_ok).pack(side="left", padx=6)
    tk.Button(buttons, text="Cancel", width=10, command=on_cancel).pack(side="left", padx=6)

    root.mainloop()
    return result.get("value")
