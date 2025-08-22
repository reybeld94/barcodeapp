from flask import request, jsonify
from server.queue_handler import command_queue
from config import OPERATION_MAP


def register_routes(app):
    @app.route("/clockin", methods=["POST"])
    def clockin():
        data = request.json
        print(f"📥 /clockin recibido: {data}")
        if not data.get("user"):
            return jsonify({"status": "error", "msg": "Falta user"}), 400
        command_queue.put({"type": "clockin", **data})
        return jsonify({"status": "ok", "msg": "🕒 ClockIn encolado"})

    @app.route("/clockin-wo", methods=["POST"])
    def clockin_wo():
        data = request.json
        print(f"📥 /clockin-wo recibido: {data}")
        user = data.get("user")
        operation = data.get("operation", "").upper()
        part_number = data.get("part_number")
        wo_number = data.get("wo_number")

        if not user or not operation or not part_number or not wo_number:
            return jsonify({"status": "error", "msg": "Faltan campos requeridos"}), 400

        if operation not in OPERATION_MAP:
            return jsonify({"status": "error", "msg": f"Operación desconocida: {operation}"}), 400

        command_queue.put({
            "type": "clockin_wo",
            "user": user,
            "operation": operation,
            "part_number": part_number,
            "wo_number": wo_number
        })
        return jsonify({"status": "ok", "msg": f"📋 WO ClockIn encolado ({OPERATION_MAP[operation]})"})

    @app.route("/clockout", methods=["POST"])
    def clockout():
        data = request.json
        print(f"📥 /clockout recibido: {data}")
        if not data.get("user") or not data.get("wo") or not data.get("qty"):
            return jsonify({"status": "error", "msg": "Faltan datos"}), 400
        command_queue.put({"type": "clockout", **data})
        return jsonify({"status": "ok", "msg": "⏳ ClockOut encolado"})
