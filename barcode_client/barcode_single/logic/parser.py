# logic/parser.py

def parse_scan_code(code, last_user=None):
    if code.startswith("A#"):
        return "clockin", {"user": code[2:]}

    elif code.startswith("IW"):
        wo, rest = code[2:].split("O")
        op, router = rest.split("R")
        return "clockin_wo", {
            "user": last_user,
            "wo_number": wo,
            "operation": op,
            "part_number": router
        }

    elif code.startswith("CO#"):
        wo, qty = code[3:].split("-")
        return "clockout", {
            "user": last_user,
            "wo": wo,
            "qty": qty
        }

    raise ValueError("❌ Comando no reconocido")

