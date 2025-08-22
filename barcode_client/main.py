import tkinter as tk
from ui.layout import build_layout
from logic.updater import update_clock
from logic.commands import process_scan
from ui.modals import show_invalid_modal
from data.log_writer import log_entry

# Estado temporal
ctx = {}
current_user = {"id": None}
waiting_for_action = {"active": False}


def handle_scan_input(event=None):
    if ctx.get("scan_locked"):
        return
    ctx["scan_locked"] = True
    code = ctx["hidden_entry"].get().strip().upper()
    ctx["hidden_entry"].delete(0, tk.END)

    if not code:
        return

    result = process_scan(code, current_user, waiting_for_action, ctx)

    if not result:
        show_invalid_modal(ctx["root"])
        log_entry(f"❌ Invalid or unexpected code: {code}", "#ff0022", ctx["scan_listbox"])

    ctx["scan_locked"] = False


# === Lanzar ventana principal ===
root = tk.Tk()
ctx = build_layout(root)

# Conectar input oculto
ctx["hidden_entry"].bind("<Return>", handle_scan_input)

# Iniciar reloj
update_clock(ctx["clock_var"], root)

# Guardar contexto
ctx["root"] = root
ctx["current_user"] = current_user
ctx["waiting_for_action"] = waiting_for_action

# Lanzar app
root.mainloop()
