import app


def test_logout():

    client = app.app.test_client()

    with client.session_transaction() as session:
        session["user_id"] = 1
        session["username"] = "Nouman"

    response = client.get("/logout")

    assert response.status_code == 302
    assert response.location.endswith("/login")

    with client.session_transaction() as session:
        assert "user_id" not in session
        assert "username" not in session