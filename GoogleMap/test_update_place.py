import json
import pytest
from playwright.sync_api import APIRequestContext
@pytest.mark.order(3)
def test_update_place(before_each_test: APIRequestContext):
    """Test PUT /maps/api/place/update/json - Update place details"""
    
    # Read place_id from global_gm.json
    global_data_path = "c:\\PlaywrightAPITesting\\GoogleMap\\global_gm.json"
    
    with open(global_data_path, "r") as file:
        global_data = json.load(file)
    
    place_id = global_data.get("place_id")
    assert place_id, "place_id not found in global_gm.json"
    
    # Updated address
    new_address = "70 Summer walk, USA"
    
    payload = {
        "place_id": place_id,
        "address": new_address,
        "key": "qaclick123"
    }
    
    # Make PUT request
    response = before_each_test.put(
        "/maps/api/place/update/json",
        data=payload,
        params={"key": "qaclick123"}
    )
    
    # Assert status code
    assert response.status == 200, f"Expected status code 200, got {response.status}"
    
    # Get response data
    response_data = response.json()
    
    # Print formatted JSON response
    print(json.dumps(response_data, indent=4))
    
    # Assert response contains success message
    assert "msg" in response_data or "status" in response_data, f"Response should contain 'msg' or 'status': {response_data}"
    
    # Update global_gm.json with the new address and update status
    global_data["address"] = new_address
    global_data["updated"] = True
    global_data["update_message"] = response_data.get("msg")
    global_data["update_status"] = response_data.get("status")
    
    # Write updated data back to global_gm.json
    with open(global_data_path, "w") as file:
        json.dump(global_data, file, indent=4)
    
    print(f"Place updated successfully with new address: {new_address}")
