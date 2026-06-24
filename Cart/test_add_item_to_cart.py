import json
from playwright.sync_api import APIRequestContext
import pytest
file_path = "C:\\PlaywrightAPITesting\\global_data.json"
@pytest.mark.order(5)
@pytest.mark.dependency(scope="session", name="add_item_to_cart", depends=["create_cart"])
@pytest.mark.parametrize("pid", [1225, 1709, 1710])
def test_add_item_to_cart(before_each_test: APIRequestContext,pid):
     # Load the global data from the JSON file
    with open(file_path, "r") as file:
        data = json.load(file)
    
    cart_id = data.get("cart_id")
    # Define the item to be added to the cart
    payload = {
   "productId": pid,
   "quantity": 6
     }
    
    # Send a POST request to add an item to the cart
    response = before_each_test.post(f"/carts/{cart_id}/items", data=payload)
    
    # Assert that the response status is 201 (Created)
    assert response.status == 201
    response_json = response.json()
    new_item_id = response_json["itemId"]
    print(json.dumps(response_json, indent=4))
     # Append new item id
    data["item_id"].append(new_item_id)
    # Save updated JSON
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)
    print(f"Added Item ID: {new_item_id}")