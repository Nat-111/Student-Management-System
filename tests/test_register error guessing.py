
import app


def test_valid_registration(monkeypatch):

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

        def commit(self):
            pass

    fake_connection = FakeConnection()

    monkeypatch.setattr(
        app.mysql,
        "get_db",
        lambda: fake_connection
    )

    app.app.config["TESTING"] = True
    client = app.app.test_client()

    response = client.post("/register", data={
        "username": "NoumanTest",
        "email": "nouman_test@example.com",
        "password": "Test@123"
    })

    assert response.status_code == 302
    assert response.location.endswith("/login")


def test_duplicate_email(monkeypatch):

    class FakeCursor:
        def execute(self, query, values=None):
            pass

        def fetchone(self):
            return {"id": 1, "email": "existing@example.com"}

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

    response = client.post("/register", data={
        "username": "Nouman",
        "email": "existing@example.com",
        "password": "Test@123"
    })

    assert response.status_code == 302
    assert response.location.endswith("/register")


def test_empty_fields():

    app.app.config["TESTING"] = True
    client = app.app.test_client()

    response = client.post("/register", data={
        "username": "",
        "email": "test@example.com",
        "password": "Test@123"
    })

    assert response.status_code == 302
    assert response.location.endswith("/register")


def test_empty_email():

    app.app.config["TESTING"] = True
    client = app.app.test_client()

    response = client.post("/register", data={
        "username": "Nouman",
        "email": "",
        "password": "Test@123"
    })

    assert response.status_code == 302
    assert response.location.endswith("/register")
def test_empty_password():

    app.app.config["TESTING"] = True
    client = app.app.test_client()

    response = client.post("/register", data={
        "username": "Nouman",
        "email": "test@example.com",
        "password": ""
    })

    assert response.status_code == 302
    assert response.location.endswith("/register")