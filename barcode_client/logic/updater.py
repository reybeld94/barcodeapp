import tkinter as tk
from datetime import datetime


def update_clock(clock_var, root):
    clock_var.set(f"Time: {datetime.now().strftime('%I:%M %p').lstrip('0')}")
    root.after(1000, lambda: update_clock(clock_var, root))
