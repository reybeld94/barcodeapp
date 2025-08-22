from queue import Queue
from threading import Lock
from time import time
from server.executor import ejecutar_comando

# Cola de comandos compartida
command_queue = Queue()

# Estado de procesamiento
queue_lock = Lock()
processing = False
last_command_time = time()


def process_commands():
    global processing, last_command_time
    while True:
        command = command_queue.get()
        if command is None:
            break

        print(f"\n🟢 Nuevo comando recibido: {command}")
        with queue_lock:
            processing = True
            last_command_time = time()

        result = ejecutar_comando(command)
        print(f"✅ Resultado del comando: {result}")

        with queue_lock:
            processing = False

        command_queue.task_done()
