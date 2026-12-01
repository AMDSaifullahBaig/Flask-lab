import pytest
from app import app
@pytest.fixture
def client():
    app.config["TESTING"]=True
    with app.test_client() as client:
        yield client
def test_home(client):
    response=client.get("/")
    assert response.status_code==200
    assert response.get_data(as_text=True)=="Home here!. Use /page to go to next page"
@pytest.mark.parametrize("id",[1,2,3,4,5])
def test_page(client,id):
    response=client.get(f"/page/{id}")
    assert response.status_code==200
    assert response.get_data(as_text=True)==f"This is page {id}"
def test_page_not_found(client):
    assert client.get("/page/0").status_code==404
def test_query_datatype_mismatch(client):
    response=client.get("/page/a")
    assert response.status_code==404
def test_post(client):
    response=client.post("/home")
    assert response.status_code==404