from flask import Flask, render_template, request
from status import check_status, init_db, set_status
import logging
import os
app = Flask(__name__)
init_db()

MAX_LENGTH=25

os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logging.info("App Started")
logging.getLogger("werkzeug").setLevel(logging.WARNING)

@app.after_request
def log_request(response):
    message =(f"{request.method} {request.path} {response.status_code}")
    
    if response.status_code >= 400:
        logging.warning(message)
    else:
        logging.info(message)
    
    return response


@app.route("/")
def home_page():
    return render_template("status.html", data=check_status())

@app.route("/api/status")
def get_status():
    row = check_status()

    if row is None:
        return {"status": None}
    return {"status": {"status": row[0], "location": row[1], "time": row[2], "reason": row[3]}}

@app.post("/")
def update_status():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return {"error": "Invalid JSON"}, 400

    status = data.get("status", "")
    status_location = data.get("location", "")
    status_reason = data.get("reason", "")
    if not isinstance(status, str) or not isinstance(status_location, str) or not isinstance(status_reason, str):
        return {"error": "Status, location, and reason must be strings"}, 400
    if not status.strip() or not status_location.strip() or not status_reason.strip():
        return {"error": "Status, location, and reason are required"}, 400
    if any(len(value) > MAX_LENGTH for value in (status, status_location, status_reason)):
        return {"error": "Status, location, and reason are too long"}, 400
    
    status = status.strip()
    status_location = status_location.strip()
    status_reason = status_reason.strip()
    
    saved_time = set_status(status, status_location, status_reason)\


    return {"status": status, "location": status_location, "reason": status_reason, "time": saved_time}
