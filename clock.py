"""A simple digital clock built with Python's standard-library Tkinter."""

import tkinter as tk
from time import strftime


def update_clock() -> None:
    """Display the current time and schedule the next update."""
    time_label.config(text=strftime("%H:%M:%S"))
    date_label.config(text=strftime("%A, %B %d, %Y"))
    root.after(1000, update_clock)


root = tk.Tk()
root.title("Digital Clock")
root.configure(bg="#1e1e2e")
root.resizable(False, False)

time_label = tk.Label(
    root,
    font=("Helvetica", 48, "bold"),
    foreground="#cdd6f4",
    background="#1e1e2e",
)
time_label.pack(padx=30, pady=(24, 4))

date_label = tk.Label(
    root,
    font=("Helvetica", 16),
    foreground="#a6adc8",
    background="#1e1e2e",
)
date_label.pack(padx=30, pady=(0, 24))

update_clock()
root.mainloop()