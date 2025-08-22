import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from config import MODAL_BG, FONT_CODE


def show_qty_modal(root, uid, wo, on_submit, ctx):
    ctx["modal_active"] = True
    print("🔵 [DEBUG] show_qty_modal: iniciando modal...")

    modal = tk.Toplevel(root)
    modal.title("Enter Quantity")
    modal.geometry("350x200+{}+{}".format(
        root.winfo_screenwidth() // 2 - 175,
        root.winfo_screenheight() // 2 - 100
    ))
    modal.configure(bg="#f0f0f0")

    print("🔵 [DEBUG] modal creado y configurado")

    modal.transient(root)
    modal.grab_set()
    print("🟡 [DEBUG] grab_set aplicado")

    tk.Label(modal, text=f"Work Order: {wo}", font=("Segoe UI", 14, "bold"), bg="#f0f0f0").pack(pady=(20, 5))
    tk.Label(modal, text="Enter Quantity:", font=("Segoe UI", 12), bg="#f0f0f0").pack()

    qty_entry = tk.Entry(modal, font=("Segoe UI", 12), justify="center")
    qty_entry.pack(pady=10)

    print("🔵 [DEBUG] entry creado y enfocado")

    def submit():
        print("🟢 [DEBUG] submit ejecutado")
        qty = qty_entry.get().strip()
        print(f"🔎 [DEBUG] qty ingresado: '{qty}'")
        if not qty.isdigit():
            print("❌ [DEBUG] qty inválido (no numérico)")
            messagebox.showerror("Invalid Input", "Quantity must be a number.")
            modal.lift()
            return
        print("✅ [DEBUG] qty válido, destruyendo modal...")
        modal.grab_release()
        modal.destroy()
        ctx["modal_active"] = False  # ✅ Liberar flag aquí

        try:
            print("📤 [DEBUG] llamando a on_submit()")
            on_submit(int(qty))
        except Exception as e:
            print(f"❌ [DEBUG] error en on_submit: {e}")
            messagebox.showerror("Error", f"Clock Out failed:\n{e}")

    tk.Button(modal, text="Submit", font=("Segoe UI", 12), command=submit).pack(pady=10)
    modal.bind("<Return>", lambda e: submit())

    print("🟢 [DEBUG] Modal mostrado correctamente")


def show_invalid_modal(root):
    modal = tk.Toplevel(root)
    modal.overrideredirect(True)
    modal.configure(bg="#ffeeee")
    modal.geometry("400x300+{}+{}".format(
        root.winfo_screenwidth() // 2 - 200,
        root.winfo_screenheight() // 2 - 150
    ))

    frame = tk.Frame(modal, bg="#ffeeee")
    frame.pack(expand=True, fill=tk.BOTH)

    if os.path.exists("scanner_error.png"):
        img = Image.open("scanner_error.png")
        img.thumbnail((100, 100))
        icon = ImageTk.PhotoImage(img)
        img_label = tk.Label(frame, image=icon, bg="#ffeeee")
        img_label.image = icon
        img_label.pack(pady=(20, 10))
    else:
        tk.Label(frame, text="📷", font=("Segoe UI", 48), bg="#ffeeee", fg="#990000").pack(pady=(20, 10))

    tk.Label(frame, text="Invalid scan input", font=("Segoe UI", 18, "bold"), fg="#990000", bg="#ffeeee").pack()
    tk.Label(frame, text="Try Again", font=("Segoe UI", 14), fg="#990000", bg="#ffeeee").pack(pady=(10, 20))

    modal.after(3000, modal.destroy)


def show_already_clocked_modal(root):
    modal = tk.Toplevel(root)
    modal.overrideredirect(True)
    modal.configure(bg="#fff8e1")
    modal.geometry("420x200+{}+{}".format(
        root.winfo_screenwidth() // 2 - 210,
        root.winfo_screenheight() // 2 - 100
    ))

    frame = tk.Frame(modal, bg="#fff8e1")
    frame.pack(expand=True, fill=tk.BOTH)

    tk.Label(frame, text="⚠️", font=("Segoe UI", 48), bg="#fff8e1", fg="#ff8800").pack(pady=(20, 10))
    tk.Label(frame, text="This Work Order is already clocked in.", font=("Segoe UI", 16, "bold"),
             fg="#cc6600", bg="#fff8e1").pack()

    modal.after(3000, modal.destroy)


def show_waiting_action_modal(root, user_id):
    modal = tk.Toplevel(root)
    modal.overrideredirect(True)
    modal.configure(bg="#e1f5fe")
    modal.geometry("400x200+{}+{}".format(
        root.winfo_screenwidth() // 2 - 200,
        root.winfo_screenheight() // 2 - 100
    ))

    frame = tk.Frame(modal, bg="#e1f5fe")
    frame.pack(expand=True, fill=tk.BOTH)

    tk.Label(frame, text="👤", font=("Segoe UI", 42), bg="#e1f5fe", fg="#0277bd").pack(pady=(15, 5))
    tk.Label(frame, text=f"User {user_id} Ready", font=("Segoe UI", 16, "bold"), fg="#01579b", bg="#e1f5fe").pack()
    tk.Label(frame, text="Scan an action barcode", font=("Segoe UI", 14), fg="#01579b", bg="#e1f5fe").pack(pady=(5, 10))

    modal.after(10000, modal.destroy)
