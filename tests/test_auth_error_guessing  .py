import app


def test_access_students_without_login():

    client = app.app.test_client()

    response = client.get("/students")

    assert response.status_code == 302
    assert response.location.endswith("/login")
def test_access_dashboard_without_login():

    client = app.app.test_client()

    response = client.get("/dashboard")

    assert response.status_code == 302
    assert response.location.endswith("/login")    