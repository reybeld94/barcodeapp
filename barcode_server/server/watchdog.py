import time
import subprocess
from config import TIMEOUT_SECONDS, KIOSK_EXE_NAME, KIOSK_SHORTCUT
from server.queue_handler import processing, last_command_time, queue_lock


def watchdog_loop():
    global processing
    while True:
        time.sleep(5)
        with queue_lock:
            if processing and (time.time() - last_command_time > TIMEOUT_SECONDS):
                print("⛔ Cola bloqueada. Reiniciando Mie.Kiosk.exe...")
                restart_kiosk()
                processing = False


def restart_kiosk():
    print("🔁 Reiniciando proceso Mie.Kiosk.exe")
    subprocess.call(["taskkill", "/F", "/IM", KIOSK_EXE_NAME], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(3)
    subprocess.Popen(["cmd", "/c", "start", "", KIOSK_SHORTCUT], shell=True)
    time.sleep(15)
