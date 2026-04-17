import json
import requests
from faker import Faker

base_url="https://gorest.co.in"
header={
    "Authorization":"Bearer 23b7003d16c9686ae4caed487010c44f74b7af584ff46c0eab31d10afdd19451",
    "content-type":"application/json"
}
f=Faker()
class API_Chaining:
    def __init__(self):
        self.user_id=None
    
    def post_req(self):
        data={
            "name":f.name(),
            "gender":"female", 
            "email":f.email(), 
            "status":"active"
        }
        res=requests.post(base_url+"/public/v2/users",json=data,headers=header)
        assert res.status_code==201
        
        self.user_id=res.json()["id"]
        assert "id" in res.json()
        #assert res.json["status"]==["active"]
        assert "application/json" in res.headers["content-type"]
        
        print("\n****user Created\n****",json.dumps(res.json(),indent=4))


    def get_user(self):
        res=requests.get(base_url+f"/public/v2/users/{self.user_id}",headers=header)
        print("\n****get Created user\n****",json.dumps(res.json(),indent=4))
        assert res.status_code==200


obj=API_Chaining()
obj.post_req()
obj.get_user()