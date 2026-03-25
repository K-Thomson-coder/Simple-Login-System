from fastapi.testclient import TestClient # to make HTTP request to FastAPI without actually running the server
from app.main import app # my FastAPI app instance from main.py

client = TestClient(app) # client [TestClient()] acts like a mini browser 
# can call endpoints through client.post() client.get()


def test_register_user() :

    email = "test@example.com"
    username = "testuser"
    password = "password123"

    response = client.post(                     # POST request to the /auth/register endpoint
        "/auth/register",
        json = {                                #
            "email" : email,                    #   Body of the request
            "username" : username,              #   Mimicking what a real user woud send
            "password" : password               #
        }
    )

    assert response.status_code == 200  # check if response returns 200 [everything OK] | test fails if endpoint fails
    data = response.json()  # parse the response JSON into Python dictionary

    assert data["email"] == email               # check email
    assert data["username"] == username         # check username
    assert "id" in data                         # check id field exists


def test_login_user() :
    
    email = "test@login.com"
    username = "logintest"
    password = "loginpassword"

    client.post(
    "/auth/register",
        json = {
            "email" : email,
            "username" : username,
            "password" : password
        }
    )


    response = client.post(
        "/auth/login",
        data = {
            "username" : email,
            "password" : password,
            "scope" : "",
            "client_id" : "",
            "client_secret" : ""
        }
    )

    assert response.status_code == 200
    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_token_verification() :

    email = "test@token.com"
    username = "tokentest"
    password = "tokenpassword"

    client.post(
        "/auth/register",
        json = {
            "email" : email,
            "username" : username,
            "password" : password
        }
    )


    response = client.post(
        "/auth/login",
        data = {
            "username" : email,
            "password" : password,
            "scope" : "",
            "client_id" : "",
            "client_secret" : ""
        }
    )

    assert response.status_code == 200
    data = response.json()

    token = data["access_token"]

    response_f = client.get(
        "/users/me",
        headers = {
            "Authorization" : f"Bearer {token}"
        }
    )

    assert response_f.status_code == 200
    data_f = response_f.json()

    assert data["email"] == email
    assert data["username"] == username
    assert "id" in data


def test_invalid_credential() :

    client.post(
        "/auth/register",
        json = {
            "email" : "cred@test.com",
            "username" : "credtest",
            "password" : "credpassword"
        }
    )

    response_e = client.post(
        "/auth/login",
        data = {
            "username" : "invalid@cred.com",
            "password" : "credpassword",
            "scope" : "",
            "client_id" : "",
            "client_secret" : ""
        }
    )

    assert response_e.status_code == 400
    assert response_e.json() == {"detail" : "Invalid credentials"}

    response_p = client.post(
        "/auth/login",
        data = {
            "username" : "cred@test.com",
            "password" : "invalidpassword",
            "scope" : "",
            "client_id" : "",
            "client_secret" : ""
        }
    )

    assert response_p.status_code == 400
    assert response_p.json() == {"detail" : "Invalid credentials"}