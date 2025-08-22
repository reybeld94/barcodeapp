import threading
import time
import requests
from data.log_writer import log_entry
from config import SERVER_URL

def esperar_confirmacion(cmd_id, tipo, user_id, extra, ctx, validator_fn, success_msg, fail_msg):
    def loop():
        while True:
            try:
                res = requests.get(f"{SERVER_URL}/status/{cmd_id}")
                status = res.json().get("status", "unknown")

                if status == "done":
                    ctx["procesando"] = False
                    time.sleep(2)
                    if tipo == "clockin":
                        wo = extra
                        if validator_fn(user_id, wo):
                            log_entry(success_msg, "#15ff00", ctx["scan_listbox"])
                        else:
                            log_entry(fail_msg, "#ff0022", ctx["scan_listbox"])
                    elif tipo == "clockout":
                        wo, qty = extra
                        if validator_fn(user_id, wo, qty):
                            log_entry(success_msg, "#15ff00", ctx["scan_listbox"])
                        else:
                            log_entry(fail_msg, "#ff0022", ctx["scan_listbox"])
                    return

                elif status == "failed":
                    ctx["procesando"] = False
                    log_entry("❌ Server failed to execute the command.", "#ff0022", ctx["scan_listbox"])
                    return

                elif status == "processing":
                    print("⏳ Aún procesando...")  # opcional

                elif status == "pending":
                    print("⌛ Aún en cola...")  # opcional

            except Exception as e:
                print(f"⚠️ Error consultando status: {e}")

            time.sleep(1)  # esperar antes de volver a preguntar

    threading.Thread(target=loop, daemon=True).start()

