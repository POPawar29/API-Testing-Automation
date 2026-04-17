import requests
import json



url='https://automationexercise.com'
response=requests.get(url + "/api/productsList")
print(response.status_code)
assert response.status_code==200
json_str=json.dumps(response.json(),indent=4)
print(json_str)
assert [id] in json_str
assert json_str[id]==1