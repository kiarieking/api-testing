import requests
import json
import random
import string

BASE_URL = 'https://reqres.in/api/users'
API_TOKEN = "free_user_3EfGXtG2WfEa4Mg5vNTPbNr7epA"
USER_ID = "1"

def generate_random_name():
    return "User_"+''.join(random.choices(string.digits,k=2))

def test_get_users():
    url = f"{BASE_URL}/5"

    headers = {
        "x-api-key": API_TOKEN
    }

    response = requests.get(url,headers=headers)
    assert response.status_code == 200
    
    body = response.json()

    assert body["data"]["email"] == "charles.morris@reqres.in"
    assert "CTO" in body["support"]["text"] 

def test_create_user():
    url = f"{BASE_URL}"
    data = {"email":"user_1@email.com","first_name":"User1","last_name":"Test","avatar":"https://reqres.in/img/faces/3-image.jpg"}
    header = {"x-api-key": API_TOKEN}
    response = requests.post(url, json=data, headers=header)
    user_id = response.json().get("id")
    print(user_id)
    assert response.status_code == 201


def test_update_user():
    url = f"{BASE_URL}/{USER_ID}"
    data = {"last_name":"Russell"}
    header = {"x-api-key": API_TOKEN}
    response = requests.put(url, json=data, headers=header)
    assert response.status_code == 200

def test_delete_user():
    url = f"{BASE_URL}/{USER_ID}"
    header = {"x-api-key": API_TOKEN}
    response = requests.delete(url, headers=header)
    assert response.status_code == 204
