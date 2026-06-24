import json
import pytest
from playwright.sync_api import APIRequestContext
@pytest.mark.order(2)
def test_get_place(before_each_test: APIRequestContext):
    """Test GET /maps/api/place/get/json - Retrieve place details"""
    
    # Read place_id from global_gm.json
    global_data_path = "c:\\PlaywrightAPITesting\\GoogleMap\\global_gm.json"
    
    with open(global_data_path, "r") as file:
        global_data = json.load(file)
    
    place_id = global_data.get("place_id")
    assert place_id, "place_id not found in global_gm.json"
    
    # Make GET request with query parameters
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
    
    # Assert response contains location details
    assert "location" in response_data, "Response should contain 'location'"
    assert "latitude" in response_data["location"], "Location should contain 'latitude'"
    assert "longitude" in response_data["location"], "Location should contain 'longitude'"
    
    # Verify the place details match what was added
    assert response_data.get("name") == "BajajFinSer", f"Expected name 'BajajFinSer', got {response_data.get('name')}"
    assert response_data.get("address") == "29, side layout, cohen 09", f"Expected address '29, side layout, cohen 09', got {response_data.get('address')}"
    assert response_data.get("phone_number") == "(+91) 983 893 3937", f"Expected phone '(+91) 983 893 3937', got {response_data.get('phone_number')}"
    
    # Update global_gm.json with retrieved place details
    global_data["retrieved_place"] = response_data
    global_data["get_status"] = "Retrieved successfully"
    
    # Write updated data back to global_gm.json
    with open(global_data_path, "w") as file:
        json.dump(global_data, file, indent=4)
    
    print(f"Place details retrieved successfully for place_id: {place_id}")
