import tkinter as tk
from tkinter import StringVar
from PIL import Image, ImageTk
import os

from config import LOGO_PATH, BG_COLOR, FG_COLOR, FONT_MAIN, FONT_CODE


def build_layout(root):
    root.title("Barcode Terminal")
    root.configure(bg=BG_COLOR)
    root.attributes("-fullscreen", True)

    # === ENCABEZADO SUPERIOR ===
    top_frame = tk.Frame(root, bg=BG_COLOR)
    top_frame.pack(fill=tk.X, pady=10)

    # Logo
    if os.path.exists(LOGO_PATH):
        img = Image.open(LOGO_PATH)
        img.thumbnail((250, 250), Image.Resampling.LANCZOS)
        logo = ImageTk.PhotoImage(img)
        logo_label = tk.Label(top_frame, image=logo, bg=BG_COLOR)
        logo_label.image = logo
    else:
        logo_label = tk.Label(top_frame, text="[LOGO]", font=FONT_MAIN, bg=BG_COLOR, fg=FG_COLOR)
    logo_label.pack(side=tk.LEFT, padx=20)

    # Título
    title_label = tk.Label(top_frame, text="BARCODE TERMINAL", font=("Segoe UI", 20, "bold"),
                           bg=BG_COLOR, fg="#111")
    title_label.pack(side=tk.LEFT, expand=True)

    # Hora y Cierre
    clock_var = StringVar(value="Time: --:-- --")
    info_frame = tk.Frame(top_frame, bg=BG_COLOR)
    info_frame.pack(side=tk.RIGHT, padx=20)

    tk.Button(
        info_frame, text="❌", font=("Segoe UI", 14, "bold"),
        bg=BG_COLOR, fg="#cc0000", bd=0, activebackground=BG_COLOR,
        command=root.destroy, cursor="hand2"
    ).pack(anchor="e", pady=(0, 2))

    tk.Label(info_frame, textvariable=clock_var, font=("Courier New", 13, "bold"),
             bg=BG_COLOR, fg="#333").pack(anchor="e")

    # === LÍNEA DIVISORA ===
    separator = tk.Frame(root, height=2, bg="#cccccc")
    separator.pack(fill=tk.X, pady=(0, 8))

    # === CUERPO CENTRAL (MENSAJE DE ESCANEO) ===
    center_frame = tk.Frame(root, bg=BG_COLOR)
    center_frame.pack(expand=True)

    status_label = tk.Label(center_frame, text="Waiting for scan...", font=("Segoe UI", 24, "bold"),
                            bg=BG_COLOR, fg="#444")
    status_label.pack(pady=30)

    # === PANEL DE HISTORIAL INFERIOR ===
    scan_frame = tk.Frame(root, bg="#1e1e1e", bd=1, relief=tk.SOLID, highlightbackground="#555", highlightthickness=1)
    scan_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=20, pady=10)

    scan_listbox = tk.Listbox(scan_frame, font=("Courier New", 12), width=200, height=10,
                              bg="#000000", fg="#eeeeee", borderwidth=0, highlightthickness=0,
                              selectbackground="#444", selectforeground="#fff")
    scan_listbox.pack(fill=tk.X, padx=10, pady=10)

    # Input oculto
    hidden_entry = tk.Entry(root, font=FONT_CODE)
    hidden_entry.place(x=-100, y=-100)
    hidden_entry.focus_set()

    ctx = {
        "root": root,
        "clock_var": clock_var,
        "scan_listbox": scan_listbox,
        "hidden_entry": hidden_entry,
        "status_label": status_label,
        "modal_active": False
    }

    setup_focus_handling(ctx)
    return ctx


def setup_focus_handling(ctx):
    root = ctx["root"]
    hidden_entry = ctx["hidden_entry"]

    def force_focus_back(event=None):
        if ctx.get("modal_active"):
            return
        hidden_entry.focus_set()

    def enforce_app_focus():
        if not root.focus_displayof():
            root.focus_force()
            if not ctx.get("modal_active"):
                hidden_entry.focus_set()
        root.after(500, enforce_app_focus)

    root.bind_all("<Button-1>", force_focus_back)
    root.bind_all("<FocusOut>", force_focus_back)
    root.attributes("-topmost", True)
    enforce_app_focus()
