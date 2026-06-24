import json
from playwright.sync_api import APIRequestContext
import pytest
from urllib3 import request
@pytest.mark.order(3)
def test_get_all_products(before_each_test: APIRequestContext):
       
       response  = before_each_test.get("/products/1225")
       print (response.json())    
       assert response.status == 200
       print(response.status)
       print (json.dumps(response.json(),indent=4))
       