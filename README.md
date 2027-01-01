# pythonroommatestatus

A small Flask web app that lets my roommate know my current posted status, location, and reason, so whereabouts can be checked.

## Features
- JSON API (`GET /api/status`) returns labelled fields
- Request logging (warnings for failed requests)
- 15 pytest tests, plus a Postman collection
- Server-side validation with clear error messages: rejects invalid JSON, non-text values, empty fields, and inputs over 25 characters; trims extra spaces before saving

## Getting started

1. Clone the repo:
   `git clone https://github.com/adrien7777/pythonroommatestatus.git`
2. Go into the folder:
   `cd pythonroommatestatus`
3. Create and activate a virtual environment:
   `python3 -m venv venv` then `source venv/bin/activate`
4. Install the requirements:
   `pip install -r requirements.txt`
5. Run the app:
   `python app.py`   <- or the flask command, whichever is right
6. Open http://127.0.0.1:5000 in your browser.

## API 

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Main page (HTML) showing the current status |
| GET | `/api/status` | Latest saved status as JSON |
| POST | `/` | Save a new status (JSON body) |

A Postman collection is in postman/. Import it into Postman. base_url defaults to http://127.0.0.1:5000. If Flask prints a different address when it starts, change base_url in the collection's Variables tab.

### POST /

**Request body** (JSON, all fields required, strings, max 25 char each):
```json
{"status": "coding", "location": "home", "reason": "project"}
```

**Success: 200**
```json
"Status returned successfully"
```

**Errors: 400**

| Problem | Response |
|---|---|
| Body is not a JSON object | `{"error": "Invalid JSON}`|
|A field is not a string || Body is not a JSON object | `{"error": "Invalid JSON"}` |
| A field is not a string | `{"error": "Status, location, and reason must be strings"}` |
| A field is missing or empty | `{"error": "Status, location, reason are required"}` |
| A field is longer than 25 characters | `{"error": "Status, location, and reason are too long"}` |

### GET /api/status

**Response: 200**
```json
{"status": {"status": "...", "location": "...", "time": "...", "reason": "..."}}
```

Returns `{"status": null}` if nothing has been saved yet.

### Logging

Every request is logged to `logs/apps.log` (method, path, status code. Errors (4##/5##) are logged at WARNING while request bodies are not logged for privacy).

## Testing 

Run the test suite (15 tests) from the project folder with the virtual environment active: `pytest`

A Postman collection is in `postman/`. Import it into Postman and set `base_url` to your Flask address (default is `http://127.0.0.1:5000`).
