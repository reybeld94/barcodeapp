from flask import Flask
from threading import Thread
from server.routes import register_routes
from server.queue_handler import process_commands
from server.watchdog import watchdog_loop

app = Flask(__name__)
register_routes(app)

if __name__ == "__main__":
    print("🚀 Servidor Flask corriendo en http://0.0.0.0:8080")
    Thread(target=process_commands, daemon=True).start()
    Thread(target=watchdog_loop, daemon=True).start()
    app.run(host="0.0.0.0", port=8080)
