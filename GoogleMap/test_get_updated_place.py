import json
import pytest
from playwright.sync_api import APIRequestContext
@pytest.mark.order(4)
def test_get_updated_place(before_each_test: APIRequestContext):
    """Test GET /maps/api/place/get/json - Verify updated place details"""
    
    # Read place_id from global_gm.json
    global_data_path = "c:\\PlaywrightAPITesting\\GoogleMap\\global_gm.json"
    
    with open(global_data_path, "r") as file:
        global_data = json.load(file)
    
    place_id = global_data.get("place_id")
    assert place_id, "place_id not found in global_gm.json"
    
    # Expected updated address
    expected_address = "70 Summer walk, USA"
    
    # Make GET request to retrieve updated place details
    response = before_each_test.get(
        "/maps/api/place/get/json",
        params={
            "place_id": place_id,
            "key": "qaclick123"
        }
    )
    
    # Assert status code
    assert response.status == 200, f"Expected status code 200, got {response.status}"
    
    # Get response data
    response_data = response.json()
    
    # Print formatted JSON response
    print(json.dumps(response_data, indent=4))
    
    # Verify the place details have been updated
    assert response_data.get("address") == expected_address, f"Expected address '{expected_address}', got {response_data.get('address')}"
    
    # Verify other original details are still intact
    assert response_data.get("name") == "BajajFinSer", f"Expected name 'BajajFinSer', got {response_data.get('name')}"
    assert response_data.get("phone_number") == "(+91) 983 893 3937", f"Expected phone '(+91) 983 893 3937', got {response_data.get('phone_number')}"
    
    # Update global_gm.json with the verification status
    global_data["update_verified"] = True
    global_data["verified_updated_place"] = response_data
    global_data["verified_address"] = response_data.get("address")
    
    # Write updated data back to global_gm.json
    with open(global_data_path, "w") as file:
        json.dump(global_data, file, indent=4)
    
    print(f"Update verified: Place address successfully updated to: {expected_address}")
