# === Configuración general del servidor ===

# Dirección de la base del servidor (por si necesitas en el futuro)
HOST = "0.0.0.0"
PORT = 8080

# Timeout máximo antes de que el watchdog reinicie Mie.Kiosk
TIMEOUT_SECONDS = 120

# Nombre del proceso ejecutable de Mie.Kiosk
KIOSK_EXE_NAME = "Mie.Kiosk.exe"
KIOSK_SHORTCUT = "Mie.Kiosk.lnk"

# Mapeo de operaciones válidas
OPERATION_MAP = {
    "LSC": "OP Laser Cutting",
    # Agrega más aquí si necesitas
}

# Archivos de log (puedes dejar vacío si no los quieres)
COMMAND_LOG = "command_log.jsonl"
STATUS_FILE = "command_status.json"

# Carpeta para logs
LOG_FOLDER = "logs"
