import json
import pytest
from playwright.sync_api import APIRequestContext
@pytest.mark.order(5)
def test_delete_place(before_each_test: APIRequestContext):
    """Test DELETE /maps/api/place/delete/json - Delete a place"""
    
    # Read place_id from global_gm.json
    global_data_path = "c:\\PlaywrightAPITesting\\GoogleMap\\global_gm.json"
    
    with open(global_data_path, "r") as file:
        global_data = json.load(file)
    
    place_id = global_data.get("place_id")
    assert place_id, "place_id not found in global_gm.json"
    
    payload = {
        "place_id": place_id
    }
    
    # Make DELETE request
    response = before_each_test.delete(
        "/maps/api/place/delete/json",
        data=payload,
        params={"key": "qaclick123"}
    )
    
    # Assert status code
    assert response.status == 200, f"Expected status code 200, got {response.status}"
    
    # Get response data
    response_data = response.json()
    
    # Print formatted JSON response
    print(json.dumps(response_data, indent=4))
    
    # Assert response structure
    assert response_data.get("status") == "OK", f"Expected status 'OK', got {response_data.get('status')}"
    
    # Update global_gm.json with deletion status
    global_data["deleted"] = True
    global_data["deleted_place_id"] = place_id
    global_data["delete_status"] = response_data.get("status")
    
    # Write updated data back to global_gm.json
    with open(global_data_path, "w") as file:
        json.dump(global_data, file, indent=4)
    
    print(f"Place deleted successfully: {place_id}")
