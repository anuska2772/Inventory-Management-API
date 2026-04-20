import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"]=True
    return app.test_client()

def test_get_all_products(client):
    response = client.get("/products")
    assert response.status_code==200
    assert isinstance(response.get_json(), list)