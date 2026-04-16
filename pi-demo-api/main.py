from flask import Flask, jsonify
from flask_cors import CORS
import socket
from datetime import datetime, timezone
from pathlib import Path

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes (development only)

THERMAL_PATH = Path("/sys/class/thermal/thermal_zone0/temp")


def get_hostname() -> str:
    return socket.gethostname()


# def get_cpu_temp_c() -> float:
#     """
#     Raspberry Pi exposes CPU temp in millidegrees C.
#     Example file contents: 54832 -> 54.832 C
#     """
#     raw = THERMAL_PATH.read_text(encoding="utf-8").strip()
#     return round(int(raw) / 1000.0, 1)


# def c_to_f(temp_c: float) -> float:
#     return round((temp_c * 9 / 5) + 32, 1)


def utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


@app.get("/health")
def health():
    return jsonify({"ok": True})


@app.get("/hostname")
def hostname():
    return jsonify({
        "hostname": get_hostname()
    })


# @app.get("/cpu-temp")
# def cpu_temp():
#     temp_c = get_cpu_temp_c()
#     return jsonify({
#         "cpu_temp_c": temp_c,
#         "cpu_temp_f": c_to_f(temp_c)
#     })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)