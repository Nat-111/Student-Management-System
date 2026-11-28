import app


def test_age_below_minimum(monkeypatch):

    client = app.app.test_client()

    with client.session_transaction() as session:
        session["user_id"] = 1

    response = client.post("/add-student", data={
        "name": "Ali",
        "course": "Computer Science",
        "age": "15"
    })

    assert response.status_code == 200
def test_age_at_minimum_boundary(monkeypatch):

    class FakeCursor:
        def execute(self, query, values=None):
            pass

        def close(self):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

        def commit(self):
            pass

    monkeypatch.setattr(
        app.mysql,
        "get_db",
        lambda: FakeConnection()
    )

    client = app.app.test_client()

    with client.session_transaction() as session:
        session["user_id"] = 1

    response = client.post("/add-student", data={
        "name": "Ali",
        "course": "Computer Science",
        "age": "16"
    })

    assert response.status_code == 302
    assert response.location.endswith("/students")  
def test_logged_in_user_adds_student(monkeypatch):

    class FakeCursor:
        def execute(self, query, values=None):
            pass

        def close(self):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

        def commit(self):
            pass

    monkeypatch.setattr(
        app.mysql,
        "get_db",
        lambda: FakeConnection()
    )

    client = app.app.test_client()

    with client.session_transaction() as session:
        session["user_id"] = 1

    response = client.post("/add-student", data={
        "name": "Ali",
        "course": "Computer Science",
        "age": "20"
    })

    assert response.status_code == 302
    assert response.location.endswith("/students")      