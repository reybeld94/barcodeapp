from actions.clockin import hacer_clockin
from actions.clockin_wo import hacer_clockin_workorder
from actions.clockout import hacer_clockout


def ejecutar_comando(cmd):
    try:
        tipo = cmd.get("type")
        print(f"➡️ Ejecutando tipo: {tipo}")

        if tipo == "clockin":
            return hacer_clockin(cmd["user"])
        elif tipo == "clockin_wo":
            return hacer_clockin_workorder(
                cmd["user"],
                cmd["operation"],
                cmd["part_number"],
                cmd["wo_number"]
            )
        elif tipo == "clockout":
            return hacer_clockout(
                cmd["user"],
                cmd["wo"],
                float(cmd["qty"])
            )
        else:
            return f"❌ Tipo de comando desconocido: {tipo}"

    except Exception as e:
        return f"❌ Error ejecutando comando: {str(e)}"
