import time
import pyautogui
import pygetwindow as gw
import pyperclip

from utils.images import esperar_y_localizar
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

        login = esperar_y_localizar("loginbox.png")
        if not login:
            return "❌ loginbox.png no encontrado"
        pyautogui.click(login.x + 50, login.y + 10)
        pyautogui.write(user_code)
        pyautogui.press("enter")
        time.sleep(2)

        wo_header = esperar_y_localizar("wo_header_green.png")
        if not wo_header:
            return "❌ wo_header_green.png no encontrado"
        pyautogui.click(wo_header.x, wo_header.y + 30)
        pyautogui.write(wo_number)
        pyautogui.press("enter")
        time.sleep(1)

        logout_btn = esperar_y_localizar("logout_btn.png")
        if not logout_btn:
            return "❌ logout_btn.png no encontrado"
        pyautogui.click(logout_btn)
        time.sleep(2)

        qty_label = esperar_y_localizar("quantity_label.png")
        if not qty_label:
            return "❌ quantity_label.png no encontrado"
        pyautogui.click(qty_label.x + 80, qty_label.y + 10)
        time.sleep(1)

        field_qty = esperar_y_localizar("fieldqty.png", timeout=10)
        if not field_qty:
            return "❌ fieldqty.png no encontrado"
        pyautogui.click(field_qty.x + 20, field_qty.y + 10)
        pyautogui.write(str(qty))
        pyautogui.press("enter")
        time.sleep(1)

        rem_label = esperar_y_localizar("remaining_qty.png")
        if not rem_label:
            return "❌ remaining_qty.png no encontrado"
        pyautogui.click(rem_label.x + 50, rem_label.y + 10)
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.3)
        texto = pyperclip.paste()

        try:
            remaining = float(texto.strip())
        except ValueError:
            return f"❌ No se pudo interpretar Remaining Qty: '{texto}'"

        if qty < remaining:
            status = "Incomplete"
            print("⚠️ Marcado como Incomplete")
            btn = esperar_y_localizar("incomplete_btn.png")
        else:
            status = "Complete"
            print("✅ Marcado como Complete")
            btn = esperar_y_localizar("complete_btn.png")

        if not btn:
            return f"❌ Botón '{status}' no encontrado"
        pyautogui.click(btn)

        clear_filter = pyautogui.locateCenterOnScreen("close_filter.png", confidence=0.8)
        if clear_filter:
            pyautogui.click(clear_filter)

        home_btn = pyautogui.locateCenterOnScreen("home_btn.png", confidence=0.8)
        if home_btn:
            pyautogui.click(home_btn)

        return f"✅ Clock Out '{status}' completado con qty={qty} vs remaining={remaining}"

    except Exception as e:
        return f"❌ Error: {str(e)}"
