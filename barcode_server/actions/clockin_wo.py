import time
import pyautogui
import pygetwindow as gw

from config import OPERATION_MAP
from utils.images import esperar_y_localizar
from utils.windows import activar_ventana


def hacer_clockin_workorder(user_code, operation, part_number, wo_number):
    operation_desc = OPERATION_MAP.get(operation.upper(), "Unknown Operation")

    try:
        print(f"➡️ ClockIn WO | User: {user_code}, OP: {operation}, Part: {part_number}, WO: {wo_number}")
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

        job_listing = esperar_y_localizar("job_listing.png", timeout=15)
        if not job_listing:
            return "❌ job_listing.png no encontrado"
        pyautogui.click(job_listing)
        time.sleep(5)

        wo_field = esperar_y_localizar("wo_field.png")
        if not wo_field:
            return "❌ wo_field.png no encontrado"
        pyautogui.click(wo_field.x, wo_field.y + 30)
        pyautogui.write(wo_number)
        time.sleep(0.5)

        router_numb = esperar_y_localizar("router_field.png")
        if not router_numb:
            return "❌ router_field.png no encontrado"
        pyautogui.click(router_numb.x, router_numb.y + 30)
        pyautogui.write(part_number)
        time.sleep(0.5)

        op = esperar_y_localizar("op_field.png")
        if not op:
            return "❌ op_field.png no encontrado"
        pyautogui.click(op.x, op.y + 30)
        pyautogui.write(operation_desc)
        time.sleep(0.5)

        login_btn = esperar_y_localizar("loginbtn.png")
        if not login_btn:
            return "❌ loginbtn.png no encontrado"
        pyautogui.click(login_btn)
        time.sleep(2)

        woclockin_btn = esperar_y_localizar("woclockinbtn.png")
        if not woclockin_btn:
            return "❌ woclockinbtn.png no encontrado"
        pyautogui.click(woclockin_btn)
        time.sleep(1)

        home_btn = pyautogui.locateCenterOnScreen("home_btn.png", confidence=0.8)
        if home_btn:
            pyautogui.click(home_btn)

        return "✅ WO Clock In completado"

    except Exception as e:
        return f"❌ Error: {str(e)}"
