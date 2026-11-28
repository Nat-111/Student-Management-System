
import app
from werkzeug.security import generate_password_hash


def test_valid_login(monkeypatch):

    class FakeCursor:
        def execute(self, query, values=None):
            pass

        def fetchone(self):
            return {
                "id": 1,
                "username": "Nouman",
                "email": "nouman@example.com",
                "password": generate_password_hash("Test@123")
            }

        def close(self):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

    monkeypatch.setattr(
        app.mysql,
        "get_db",
        lambda: FakeConnection()
    )

    app.app.config["TESTING"] = True
    client = app.app.test_client()

    response = client.post("/login", data={
        "email": "nouman@example.com",
        "password": "Test@123"
    })

    assert response.status_code == 302
    assert response.location.endswith("/students")

    with client.session_transaction() as session:
        assert session["user_id"] == 1
        assert session["username"] == "Nouman"


def test_invalid_email(monkeypatch):

    class FakeCursor:
        def execute(self, query, values=None):
            pass

        def fetchone(self):
            return None

        def close(self):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

    monkeypatch.setattr(
        app.mysql,
        "get_db",
        lambda: FakeConnection()
    )

    client = app.app.test_client()

    response = client.post("/login", data={
        "email": "wrong@example.com",
        "password": "Test@123"
    })

    assert response.status_code == 302
    assert response.location.endswith("/login")
def test_wrong_password(monkeypatch):

    class FakeCursor:
        def execute(self, query, values=None):
            pass

        def fetchone(self):
            return {
                "id": 1,
                "username": "Nouman",
                "email": "nouman@example.com",
                "password": generate_password_hash("Correct@123")
            }

        def close(self):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

    monkeypatch.setattr(
        app.mysql,
        "get_db",
        lambda: FakeConnection()
    )

    client = app.app.test_client()

    response = client.post("/login", data={
        "email": "nouman@example.com",
        "password": "Wrong@123"
    })

    assert response.status_code == 302
    assert response.location.endswith("/login")
def test_already_logged_in():

    client = app.app.test_client()

    with client.session_transaction() as session:
        session["user_id"] = 1

    response = client.get("/login")

    assert response.status_code == 302
    assert response.location.endswith("/students")    