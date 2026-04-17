import requests
import json
from faker import Faker


token="23b7003d16c9686ae4caed487010c44f74b7af584ff46c0eab31d10afdd19451"
fake=Faker()
header={
    "authorization":f"Bearer {token}",
    "Content-Type" : "application/json"
    
    }
url='https://gorest.co.in'

def Create_User():
    payload={"name":"prajakta",
            "gender":"female", 
            "email":fake.email(), 
            "status":"active"}

    response=requests.post(url+"/public/v2/users",json=payload,headers=header)
    assert response.status_code==201,"incorrect code"
    data=json.dumps(response.json(),indent=4)
    print(data)
    user_id = response.json()["id"]     #fetch the id fron json body

    assert "id" in response.json()
    assert "name" in response.json()
    assert response.json()["name"] == "prajakta"

    return user_id

def update_user_details(user_id):
    payload={"name":"nilesh43",
            "gender":"male", 
            "email":fake.email(), 
            "status":"Inactive"}

    response=requests.put(url+f"/public/v2/users/{user_id}",json=payload,headers=header)
    
    assert response.status_code==200,"incorrect code"
    data=json.dumps(response.json(),indent=4)
    print(data)

def get_all_users():

    response=requests.get(url+f"/public/v2/users",headers=header)
        
    assert response.status_code==200,"incorrect code"
    data=json.dumps(response.json(),indent=4)
    print(data)


def delete_user(user_id):
    response=requests.delete(url+f"/public/v2/users/{user_id}",headers=header)
        
    assert response.status_code==204,"incorrect code"
    print("deleted")


#call
user_id=Create_User()
update_user_details(user_id)
delete_user(user_id)