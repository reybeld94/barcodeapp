import time
import os
from datetime import datetime
import tkinter as tk  # Necesario para Listbox.itemconfig si lo usas directamente

def log_entry(msg, color="#000", listbox=None):
    """Muestra el mensaje en el Listbox (si se pasa) y guarda el log."""
    if listbox:
        listbox.insert(0, msg)
        listbox.itemconfig(0, {'fg': color})
        if listbox.size() > 100:
            listbox.delete(100, tk.END)
    save_log_line(msg)

def save_log_line(msg):
    """Guarda el mensaje con timestamp en el archivo log del día."""
    today = datetime.now().strftime("%Y-%m-%d")
    log_file = f"logs/{today}_log.txt"
    os.makedirs("logs", exist_ok=True)
    timestamp = datetime.now().strftime("%I:%M:%S %p").lstrip("0")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {msg}\n")
