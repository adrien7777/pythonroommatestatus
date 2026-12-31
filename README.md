# pythonroommatestatus
A project so that I won't get locked out again

## API 

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Main page (HTML) showing the current status |
| GET | `/api/status` | Latest saved status as JSON |
| POST | `/` | Save a new status (JSON body) |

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
