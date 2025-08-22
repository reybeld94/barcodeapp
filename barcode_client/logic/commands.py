import re
import time
import threading
import tkinter as tk
from logic.status_checker import esperar_confirmacion
from logic.backend import send_clockin_wo, send_clockout
from logic.validation import *
from ui.modals import show_waiting_action_modal, show_invalid_modal, show_qty_modal
from data.log_writer import log_entry, save_log_line
from data.state import clocked_wos
from config import OPERATION_MAP


def process_scan(code, current_user, waiting_for_action, ctx):
    code = code.strip().upper()
    print(f"🟢 [DEBUG] process_scan → Recibido código: {code}")

    if code.startswith("A#"):
        print("🔵 [DEBUG] Escaneo de usuario detectado")
        user_id = code[2:]
        if not user_id.isdigit():
            print("❌ [DEBUG] Código de usuario inválido")
            return False
        current_user["id"] = user_id
        waiting_for_action["active"] = True
        print(f"✅ [DEBUG] Usuario asignado: {user_id}")
        log_entry(f"🧑 User {user_id} ready. Awaiting action...", "#15ff00", ctx["scan_listbox"])
        show_waiting_action_modal(ctx["root"], user_id)
        return True

    if waiting_for_action["active"] and current_user.get("id"):
        print("🔵 [DEBUG] Acción esperada: hay usuario activo y se espera acción")
        user_id = current_user["id"]

        if code.startswith("IW"):
            print("🟣 [DEBUG] Código de CLOCK IN detectado")
            parsed = parse_action_code(code)
            if not parsed:
                print("❌ [DEBUG] Código IW inválido")
                return False

            wo, op_id, router_id = parsed
            print(f"🔹 [DEBUG] IW parsed: WO={wo}, OP_ID={op_id}, ROUTER_ID={router_id}")
            op_name = OPERATION_MAP.get(op_id)
            if not op_name:
                print("❌ [DEBUG] Operation ID desconocido")
                log_entry(f"❌ Unknown Operation ID: {op_id}", "#ff0022", ctx["scan_listbox"])
                return False

            # 🔒 VALIDACIÓN PREVIA
            if validar_pre_clockin(user_id):
                log_entry("⚠️ Clock In denied. You are already clocked in to another Work Order. Please check at your kiosk.", "#ff0022", ctx["scan_listbox"])
                return True

            # Mostrar animación de "Processing..."
            mostrar_animacion_procesando(ctx["scan_listbox"], ctx)

            def ejecutar_clockin():
                try:
                    cmd_id = send_clockin_wo(user_id, op_name, wo, router_id)
                    if not cmd_id:
                        ctx["procesando"] = False
                        log_entry("❌ Clock In no pudo ser encolado en el servidor", "#ff0022", ctx["scan_listbox"])
                        return True

                    esperar_confirmacion(
                        cmd_id=cmd_id,
                        tipo="clockin",
                        user_id=user_id,
                        extra=wo,
                        ctx=ctx,
                        validator_fn=validar_post_clockin,
                        success_msg=f"✅ Clock In registrado correctamente para WO {wo}",
                        fail_msg="❌ Clock In no se reflejó en MIE"
                    )

                except Exception as e:
                    ctx["procesando"] = False
                    log_entry(f"❌ Exception during Clock In: {e}", "#ff0022", ctx["scan_listbox"])

                finally:
                    current_user["id"] = None
                    waiting_for_action["active"] = False
                    print("✅ [DEBUG] Clock In finalizado. Flags reiniciadas.")

            threading.Thread(target=ejecutar_clockin).start()
            return True


        elif code.startswith("OW#"):
            wo_number = code[3:]

            if ctx.get("last_code") == code:
                log_entry("⚠️ Duplicate scan detected. Ignoring...", "#fffb00", ctx["scan_listbox"])
                return False

            ctx["last_code"] = code

            if not wo_number.isdigit():
                log_entry("❌ Clock Out: WO number no es válido", "#ff0022", ctx["scan_listbox"])
                show_invalid_modal(ctx["root"])
                return False

            if not user_id:
                log_entry("❌ Clock Out: No user ID available", "#ff0022", ctx["scan_listbox"])
                show_invalid_modal(ctx["root"])
                return False

            # 🔒 Validación previa al Clock Out
            if not validar_pre_clockout(user_id, wo_number):
                log_entry("⚠️ Clock Out denied. You cannot clock out of this Work Order. Please check at your kiosk.",
                          "#ff0022", ctx["scan_listbox"])
                return True

            current_user["id"] = None
            waiting_for_action["active"] = False
            ctx["modal_active"] = True


            def on_qty_submit(qty, uid=user_id):
                def task():
                    try:
                        mostrar_animacion_procesando(ctx["scan_listbox"], ctx)
                        cmd_id = send_clockout(user_id, wo_number, qty)

                        if not cmd_id:
                            ctx["procesando"] = False
                            log_entry("❌ Clock Out no pudo ser encolado en el servidor", "#ff0022", ctx["scan_listbox"])
                            return

                        esperar_confirmacion(
                            cmd_id=cmd_id,
                            tipo="clockout",
                            user_id=user_id,
                            extra=(wo_number, qty),
                            ctx=ctx,
                            validator_fn=validar_post_clockout,
                            success_msg=f"✅ Clock Out registrado para WO {wo_number}",
                            fail_msg="❌ Clock Out no se reflejó en MIE"
                        )

                    except Exception as e:
                        ctx["procesando"] = False
                        log_entry(f"❌ Error at Clock Out: {str(e)}", "#ff0022", ctx["scan_listbox"])
                    finally:
                        ctx["modal_active"] = False
                threading.Thread(target=task).start()
            ctx["root"].after(100, lambda: show_qty_modal(ctx["root"], user_id, wo_number, on_qty_submit, ctx))
            return True
    return False


def parse_action_code(code):
    match = re.fullmatch(r"IW(\d+)O(\d+)R(\d+)", code)
    if not match:
        return None
    wo, op_id, router_id = match.groups()
    return wo, op_id, router_id


def mostrar_animacion_procesando(listbox, ctx):
    dots = 0
    ctx["procesando"] = True

    listbox.insert(tk.END, "⏳ Processing.")

    def animar():
        dots = 0
        while ctx.get("procesando", False):
            dots_str = "." * (dots % 4)
            mensaje = f"⏳ Processing{dots_str}"
            dots += 1

            # Buscar y actualizar la línea que contiene "⏳ Processing"
            for i in range(listbox.size()):
                if "⏳ Processing" in listbox.get(i):
                    listbox.delete(i)
                    listbox.insert(i, mensaje)
                    listbox.itemconfig(i, fg="#999999")
                    break

            time.sleep(0.5)

        # Al finalizar, eliminar la línea con "⏳ Processing"
        for i in range(listbox.size()):
            if "⏳ Processing" in listbox.get(i):
                listbox.delete(i)
                break

    threading.Thread(target=animar, daemon=True).start()

