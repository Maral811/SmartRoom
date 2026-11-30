
import socket
import json
import random
import threading
import time
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
UDP_PORT = 5001
TCP_PORT = 5002
WEB_PORT = 8000

room = {
    "temperature": 23.0,
    "humidity": 50,
    "fan": False,
    "threshold": 28,
    "logs": []
}

lock = threading.Lock()


def add_log(message):
    with lock:
        entry = time.strftime("%H:%M:%S") + " | " + message
        room["logs"].insert(0, entry)
        room["logs"] = room["logs"][:15]


def udp_receiver():
    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind((HOST, UDP_PORT))
    print("UDP receiver started on port", UDP_PORT)

    while True:
        data, address = server.recvfrom(1024)
        reading = json.loads(data.decode())

        with lock:
            room["temperature"] = reading["temperature"]
            room["humidity"] = reading["humidity"]

        add_log(
            f"UDP | Temperature: {reading['temperature']}°C, "
            f"Humidity: {reading['humidity']}%"
        )


def sensor_simulator():
    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    while True:
        reading = {
            "temperature": round(random.uniform(21, 30), 1),
            "humidity": random.randint(40, 60)
        }

        client.sendto(
            json.dumps(reading).encode(),
            (HOST, UDP_PORT)
        )

        time.sleep(2)


def tcp_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, TCP_PORT))
    server.listen(5)

    print("TCP server started on port", TCP_PORT)

    while True:
        connection, address = server.accept()

        with connection:
            command = connection.recv(1024).decode().strip()

            if command == "FAN_ON":
                with lock:
                    room["fan"] = True
                response = "Fan turned ON successfully"

            elif command == "FAN_OFF":
                with lock:
                    room["fan"] = False
                response = "Fan turned OFF successfully"

            elif command.startswith("THRESHOLD:"):
                try:
                    value = float(command.split(":", 1)[1])

                    if not 15 <= value <= 40:
                        raise ValueError("Invalid range")

                    with lock:
                        room["threshold"] = value

                    response = f"Alert threshold set to {value}°C"

                except ValueError:
                    response = "Invalid temperature threshold"

            else:
                response = "Unknown command"

            connection.sendall(response.encode())
            add_log("TCP | " + command + " | " + response)
            print("TCP received:", command)


def send_tcp(command):
    with socket.create_connection((HOST, TCP_PORT), timeout=3) as client:
        client.sendall(command.encode())
        return client.recv(1024).decode()


class DashboardHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        content = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path == "/":
            file = Path(__file__).with_name("index.html")
            content = file.read_bytes()

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)

        elif self.path == "/api/state":
            with lock:
                state = {
                    "temperature": room["temperature"],
                    "humidity": room["humidity"],
                    "fan": room["fan"],
                    "threshold": room["threshold"],
                    "logs": list(room["logs"])
                }

            self.send_json(state)

        else:
            self.send_json({"message": "Not found"}, 404)

    def do_POST(self):
        try:
            size = int(self.headers.get("Content-Length", 0))
            if size > 4096:
                self.send_json({"message": "Request too large"}, 413)
                return
            body = json.loads(self.rfile.read(size))
        except (ValueError, json.JSONDecodeError):
            self.send_json({"message": "Invalid request"}, 400)
            return

        if not isinstance(body, dict):
            self.send_json({"message": "Invalid request"}, 400)
            return

        if self.path == "/api/fan":
            if not isinstance(body.get("on"), bool):
                self.send_json({"message": "Invalid fan setting"}, 400)
                return

            command = "FAN_ON" if body["on"] else "FAN_OFF"

        elif self.path == "/api/threshold":
            value = body.get("threshold")

            if (isinstance(value, bool)
                    or not isinstance(value, (int, float))
                    or not 15 <= value <= 40):
                self.send_json({"message": "Invalid threshold"}, 400)
                return

            command = f"THRESHOLD:{value}"

        else:
            self.send_json({"message": "Not found"}, 404)
            return

        try:
            response = send_tcp(command)
            self.send_json({"message": response})
        except OSError:
            self.send_json({"message": "TCP server unavailable"}, 503)

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    threading.Thread(target=udp_receiver, daemon=True).start()
    threading.Thread(target=tcp_server, daemon=True).start()
    threading.Thread(target=sensor_simulator, daemon=True).start()

    time.sleep(0.3)

    print("SmartRoom is ready!")
    print(f"Open http://localhost:{WEB_PORT}")

    web_server = ThreadingHTTPServer((HOST, WEB_PORT), DashboardHandler)

    try:
        web_server.serve_forever()
    except KeyboardInterrupt:
        print("\nSmartRoom stopped.")
        web_server.server_close()
