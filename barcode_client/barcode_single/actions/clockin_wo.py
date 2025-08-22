import time
import pyautogui
import pygetwindow as gw

from config import OPERATION_MAP
from utils.windows import activar_ventana


def hacer_clockin_workorder(user_code, operation, part_number, wo_number):
    operation_desc = operation
    print(operation_desc)
    try:
        print(f"➡️ ClockIn WO | User: {user_code}, OP: {operation}, Part: {part_number}, WO: {wo_number}")
        ventanas = gw.getWindowsWithTitle("Mie Kiosk")
        if not ventanas:
            return "❌ No se encontró ventana con título 'Mie Kiosk'"

        win = ventanas[0]
        activar_ventana(win)
        time.sleep(1)

        # === Paso 0: Verificar que este en el home page ===
        pyautogui.click(153, 54)  # home_btn
        time.sleep(3)

        # === Paso 1: Login ===
        pyautogui.click(707, 465)  # login_box
        pyautogui.write(user_code)
        pyautogui.press("enter")
        time.sleep(2)

        # === Paso 2: Job Listing ===
        pyautogui.click(309, 775)  # job_listing
        time.sleep(5)

        # === Paso 3: Campos de trabajo ===
        pyautogui.click(882, 152)  # wo_field
        pyautogui.write(wo_number)
        time.sleep(1)

        pyautogui.click(1337, 154)  # router_field
        pyautogui.write(part_number)
        time.sleep(1)

        pyautogui.click(1532, 154)  # op_field
        pyautogui.write(operation_desc)
        time.sleep(1)

        # === Paso 4: Login y Clock In ===
        pyautogui.click(524, 179)  # login_btn
        time.sleep(2)

        pyautogui.click(679, 838)  # woclockin_btn
        time.sleep(1)

        pyautogui.click(1899, 677)  # clear filter
        time.sleep(1)

        # === Paso 5: Volver al home ===
        pyautogui.click(153, 54)  # home_btn

        return "✅ WO Clock In completado"

    except Exception as e:
        return f"❌ Error: {str(e)}"
