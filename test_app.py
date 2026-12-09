from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_products():
    client = app.test_client()
    response = client.get("/products")
    assert response.status_code == 200
    assert len(response.get_json()) == 2

def test_health():
    client = app.test_client()
    assert client.get("/health").get_json()["status"] == "ok"