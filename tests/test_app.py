import pytest, status
from app import app
import logging

@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test.db"
    monkeypatch.setattr(status, "DB_PATH", test_db)
    status.init_db()
    return app.test_client()



#Three Plain English Tests:

#1. When a user submits a status, location, and reason, the server should respond
#with a success code, and the status, location, and reason, should physically appear on the browser

def test_page_saves (client):
    new_data = {"status": "coding", "location": "richmond", "reason": "project"}
    response = client.post("/", json=new_data)
    assert response.status_code == 200
    saved = client.get("/api/status").get_json()
    assert saved["status"]["status"] == "coding"
    assert saved["status"]["location"] == "richmond"
    assert saved["status"]["reason"] == "project"
    

#2. When a user doesn't input one/all of the required fields, the server responds with an error code (400)
#If the fields are partially inputted, they will not be saved nor will they appear on the browser

def test_missing_input (client):
    new_data = {"status": "coding", "location": "richmond", "reason": "" }
    response = client.post("/", json=new_data)
    assert response.status_code == 400
    saved = client.get("/api/status").get_json()
    assert saved["status"] == None

#3. When a user inputs too long of a field, the server should respond with error code 400,
#and it should not save any results or appear in the browser

def test_long_input (client):

    new_data = {"status": "coding", "location": "richmond", "reason": "thisisareallylonginputthatislongerthantwentysixcharacters" }
    response = client.post("/", json=new_data)
    assert response.status_code == 400
    saved = client.get("/api/status").get_json()
    assert saved["status"] == None

#Four Bad Requests:

def test_numerical_input (client):
    new_data = {"status": 123, "location": 456, "reason": 789 }
    response = client.post("/", json=new_data)
    assert response.status_code == 400
    saved = client.get("/api/status").get_json()
    assert saved["status"] == None

def test_no_JSON (client):
    response = client.post("/", data="not json")
    assert response.status_code == 400
    saved = client.get("/api/status").get_json()
    assert saved["status"] == None

def test_empty_key(client):
    new_data = {"status": "out", "location": "library"}
    response = client.post("/", json=new_data)
    assert response.status_code == 400
    saved = client.get("/api/status").get_json()
    assert saved["status"] == None

def test_empty_object(client):
    new_data = {}
    response = client.post("/", json=new_data)
    assert response.status_code == 400
    saved = client.get("/api/status").get_json()
    assert saved["status"] == None

def test_list_input(client):
    new_data = ["status", "location", "reason"]
    response = client.post("/", json=new_data)
    assert response.status_code == 400
    saved = client.get("/api/status").get_json()
    assert saved["status"] == None

def test_order_is_logged(client, caplog):
    caplog.set_level(logging.INFO)

    client.post("/", json={"status": "Co", "location": "hom", "reason": "fun"})

    assert "POST / 200" in caplog.text

# ------------ Edge Cases ---------------

def test_25_input(client):
    new_data = {"status": "thisisexactly25characters", "location": "correct", "reason": "correct"}
    response = client.post("/", json=new_data)
    assert response.status_code == 200


def test_26_input(client):
    new_data = {"status": "thisisexactly26characters.", "location": "correct", "reason": "correct"}
    response = client.post("/", json=new_data)
    assert response.status_code == 400
    assert response.get_json()["error"] == "Status, location, and reason are too long"

def test_empty_menu(client):
    response = client.get("/api/status")
    assert response.status_code == 200
    assert response.get_json() == {"status": None}

def test_spaces_input(client):

    new_data = {"status": "   ", "location": "Home", "reason": "Coding"}

    response = client.post("/", json=new_data)

    assert response.status_code == 400
    assert response.get_json()["error"] == "Status, location, and reason are required"

def test_status_labelled(client):
    client.post("/", json={"status": "code", "location": "home", "reason": "work"})
    new_data = client.get("/api/status").get_json()
    assert new_data["status"]["status"] == "code"
    assert new_data["status"]["location"] == "home"
    assert new_data["status"]["reason"] == "work"
    assert "time" in new_data["status"]

def test_spaces_stripped(client):
    client.post("/", json={"status": "   coding   ", "location": "richmond", "reason": "work"})
    new_data = client.get("/api/status").get_json()
    assert new_data["status"]["status"] == "coding"
