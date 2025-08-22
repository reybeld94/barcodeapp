import requests
from config import SERVER_URL
from data.log_writer import log_entry
import pymssql


def send_clockin(uid):
    log_entry(f"⏰ CLOCK IN → User: {uid}", "#15ff00")
    try:
        res = requests.post(f"{SERVER_URL}/clockin", json={"user": uid}, timeout=5)
        try:
            msg = res.json().get("msg", "❓ No response")
        except ValueError:
            msg = "❌ Invalid server response"
        log_entry(f"{'✅' if res.ok else '❌'} {msg}", "#007700" if res.ok else "#990000")
    except Exception as e:
        log_entry(f"❌ Error during Clock In: {e}", "#ff0022")


def send_clockin_wo(uid, operation_name, wo_number, router_id):
    log_entry(f"📋 CLKIN WO → U:{uid} | OP:{operation_name} | WO:{wo_number} | Router:{router_id}", "#444488")
    try:
        res = requests.post(f"{SERVER_URL}/clockin-wo", json={
            "user": uid,
            "operation": operation_name,
            "wo_number": wo_number,
            "part_number": router_id
        }, timeout=10)

        try:
            data = res.json()
        except ValueError:
            log_entry(f"❌ Invalid server response: {res.text}", "#ff0022")
            return None

        msg = data.get("msg", "❓ No response")
        log_entry(f"✅ {msg}", "#15ff00")

        cmd_id = data.get("cmd_id")
        if not cmd_id:
            log_entry("❌ No cmd_id received from server", "#ff0022")
            return None

        return cmd_id  # 🔑 Aquí devuelves el ID para usarlo luego en el tracking

    except Exception as e:
        log_entry(f"❌ Error sending Clock In WO: {e}", "#ff0022")
        return None



def send_clockout(uid, wo, qty):
    print(f"🕓 [DEBUG] send_clockout() → U:{uid} | WO:{wo} | Qty:{qty}")
    log_entry(f"⏳ CLOCK OUT → U:{uid} | WO:{wo} | Qty:{qty}", "#15ff00")

    try:
        print(f"📡 [DEBUG] Enviando POST a {SERVER_URL}/clockout...")
        payload = {
            "user": uid,
            "wo": wo,
            "qty": qty
        }
        print(f"📤 [DEBUG] Payload: {payload}")
        res = requests.post(f"{SERVER_URL}/clockout", json=payload, timeout=5)
        print(f"✅ [DEBUG] Respuesta HTTP: {res.status_code}")

        try:
            data = res.json()
            msg = data.get("msg", "❓ No response")
            cmd_id = data.get("cmd_id")
            print(f"📨 [DEBUG] Mensaje del servidor: {msg}")
            print(f"🆔 [DEBUG] cmd_id recibido: {cmd_id}")
        except ValueError:
            msg = "❌ Invalid server response"
            print("❌ [DEBUG] Error al parsear JSON")
            log_entry(msg, "#990000")
            return None

        log_entry(f"✅ {msg}", "#007700" if res.ok else "#990000")

        if res.ok and cmd_id:
            return cmd_id
        else:
            return None

    except Exception as e:
        print(f"❌ [DEBUG] Excepción durante el POST: {e}")
        log_entry(f"❌ Error sending Clock Out: {e}", "#ff0022")
        return None



def get_user_fullname(user_code):
    try:
        conn = pymssql.connect(
            server='GUNDMAIN',
            user='mie',
            password='mie',
            database='GunderlinLive'
        )
        cursor = conn.cursor()
        cursor.execute("SELECT FirstName, LastName FROM [User] WHERE Code = %s", (user_code,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        if row:
            return f"{row[0]} {row[1]}"
        return user_code
    except Exception as e:
        print(f"❌ [DEBUG] Error al obtener nombre de usuario: {e}")
        return user_code
