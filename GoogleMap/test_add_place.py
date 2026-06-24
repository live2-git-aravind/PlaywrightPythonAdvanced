import json
import pytest
from playwright.sync_api import APIRequestContext
@pytest.mark.order(1)
def test_add_place(before_each_test: APIRequestContext):
    """Test POST /maps/api/place/add/json - Add a new place"""
    
    payload = {
        "location": {
            "lat": -38.383494,
            "lng": 33.427362
        },
        "accuracy": 50,
        "name": "BajajFinSer",
        "phone_number": "(+91) 983 893 3937",
        "address": "29, side layout, cohen 09",
        "types": [
            "shoe park",
            "shop"
        ],
        "website": "http://google.com",
        "language": "French-IN"
    }
    
    # Make POST request
    response = before_each_test.post(
        "/maps/api/place/add/json",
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
    assert "place_id" in response_data, "Response should contain 'place_id'"
    assert response_data.get("status") == "OK", f"Expected status 'OK', got {response_data.get('status')}"
    
    # Save place_id and other important data to global_gm.json
    place_id = response_data.get("place_id")
    
    global_data_path = "c:\\PlaywrightAPITesting\\GoogleMap\\global_gm.json"
    
    # Read existing global_gm.json
    with open(global_data_path, "r") as file:
        global_data = json.load(file)
    
    # Add place_id and other response data
    global_data["place_id"] = place_id
    global_data["status"] = response_data.get("status")
    global_data["scope"] = response_data.get("scope")
    
    # Write updated data back to global_gm.json
    with open(global_data_path, "w") as file:
        json.dump(global_data, file, indent=4)
    
    print(f"place_id saved to global_gm.json: {place_id}")
