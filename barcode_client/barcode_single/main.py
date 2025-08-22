# main.py
import keyboard
from logic.parser import parse_scan_code
from actions.clockin import hacer_clockin
from actions.clockin_wo import hacer_clockin_workorder
from actions.clockout import hacer_clockout

buffer = ""

def handle_scan(code):
    global last_user_id
    print(f"📥 Escaneado: {code}")
    try:
        tipo, datos = parse_scan_code(code, last_user_id)
        if tipo == "clockin":
            last_user_id = datos["user"]
            hacer_clockin(last_user_id)

        elif tipo == "clockin_wo":
            datos["user"] = last_user_id
            hacer_clockin_workorder(
                datos["user"], datos["operation"], datos["part_number"], datos["wo_number"]
            )

        elif tipo == "clockout":
            datos["user"] = last_user_id
            hacer_clockout(
                datos["user"], datos["wo"], float(datos["qty"])
            )

    except Exception as e:
        print(f"❌ Error: {str(e)}")


def on_key(event):
    global buffer
    if event.name == "enter":
        if buffer:
            handle_scan(buffer)
            buffer = ""
    elif len(event.name) == 1:
        buffer += event.name.upper()

keyboard.on_press(on_key)
keyboard.wait()
