from fastapi.testclient import TestClient
from main import app
from fastapi import status

Client = TestClient(app)

def test_home():
    response = Client.get("/blog/home")
    assert response.status_code == 200
    assert "home" in response.text
    
def test_register():
    response = Client.post("/user/register",
                           json = {
                               "username":"testuser",
                               "email":"testuser@gmail.com",
                               "password":"test1234"
                            }
                           )
    
    print(response.json())
    
    assert response.status_code == 201
    