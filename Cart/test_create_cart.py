import json
from playwright.sync_api import APIRequestContext
import pytest
file_path = "C:\\PlaywrightAPITesting\\global_data.json"
@pytest.mark.order(4)
@pytest.mark.dependency(scope="session",name="create_cart")
def test_create_new_cart (before_each_test: APIRequestContext):
        response = before_each_test.post("/carts")
        with open(file_path, "r") as file:
            data = json.load(file)
           
        assert response.status == 201
        print(json.dumps(response.json(),indent=4))
        data["cart_id"] = response.json()["cartId"]
        with open(file_path, "w") as file:
            json.dump(data, file,indent=4)
        #creating a new item_id list in the global_data.json file
        data["item_id"] = []
        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)