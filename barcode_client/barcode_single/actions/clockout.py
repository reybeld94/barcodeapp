import time
import pyautogui
import pygetwindow as gw
import pyperclip
from utils.windows import activar_ventana


def hacer_clockout(user_code, wo_number, qty):
    try:
        print(f"➡️ ClockOut | User: {user_code}, WO: {wo_number}, Qty: {qty}")
        ventanas = gw.getWindowsWithTitle("Mie Kiosk")
        if not ventanas:
            return "❌ No se encontró ventana con título 'Mie Kiosk'"

        win = ventanas[0]
        activar_ventana(win)
        time.sleep(1)

        # Home
        pyautogui.click(161, 57)  # home_btn
        time.sleep(4)

        # Login
        pyautogui.click(709, 466)  # login_box
        pyautogui.write(user_code)
        pyautogui.press("enter")
        time.sleep(4)

        # Input Work Order
        pyautogui.click(825, 274)  # wo_header
        pyautogui.write(wo_number)
        time.sleep(1)

        # Logout
        pyautogui.click(111, 300)  # logout_btn
        time.sleep(4)

        # Input Quantity
        pyautogui.click(839, 441)  # qty_input
        time.sleep(1)
        pyautogui.click(909, 931)
        pyautogui.write(str(qty))
        pyautogui.press("enter")
        time.sleep(1)

        # Leer Remaining Qty
        pyautogui.click(1359, 490)  # remaining_qty
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.3)
        texto = pyperclip.paste()

        try:
            remaining = float(texto.strip())
        except ValueError:
            return f"❌ No se pudo interpretar Remaining Qty: '{texto}'"

        # Evaluar si es completo o incompleto
        if qty < remaining:
            status = "Incomplete"
            print("⚠️ Marcado como Incomplete")
            pyautogui.click(759, 893)  # incomplete_btn
        else:
            status = "Complete"
            print("✅ Marcado como Complete")
            pyautogui.click(876, 900)  # complete_btn

        time.sleep(4)

        # Cerrar filtro si existe
        pyautogui.click(1882, 680)  # close_filter
        time.sleep(0.5)

        # Ir a Home
        pyautogui.click(161, 57)  # home_btn

        return f"✅ Clock Out '{status}' completado con qty={qty} vs remaining={remaining}"

    except Exception as e:
        return f"❌ Error: {str(e)}"
