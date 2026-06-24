import json
from playwright.sync_api import APIRequestContext
import pytest
from urllib3 import request
@pytest.mark.order(2)
def test_get_all_products(before_each_test: APIRequestContext):
       
       response  = before_each_test.get("/products")
       print (json.dumps(response.json(),indent=4)) 
       response  = before_each_test.get(
           "/products",
              params={ "category":"meat-seafood", "results":2 ,"available":"true"})     
       assert response.status == 200
       print (json.dumps(response.json(),indent=4))
       response  = before_each_test.get(
           "/products",
             params={ "available":"false"})
       print (json.dumps(response.json(),indent=4))