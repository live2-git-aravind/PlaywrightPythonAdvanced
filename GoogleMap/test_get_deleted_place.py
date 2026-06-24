import json
import pytest
from playwright.sync_api import APIRequestContext
@pytest.mark.order(6)
def test_get_deleted_place(before_each_test: APIRequestContext):
    """Test GET /maps/api/place/get/json - Verify deleted place returns error"""
    
    # Read place_id from global_gm.json
    global_data_path = "c:\\PlaywrightAPITesting\\GoogleMap\\global_gm.json"
    
    with open(global_data_path, "r") as file:
        global_data = json.load(file)
    
    place_id = global_data.get("deleted_place_id")
    assert place_id, "deleted_place_id not found in global_gm.json"
    
    # Make GET request with the deleted place_id
    response = before_each_test.get(
        "/maps/api/place/get/json",
        params={
            "place_id": place_id,
            "key": "qaclick123"
        }
    )
    
    # Assert status code - Deleted place should return 404
    assert response.status == 404, f"Expected status code 404 for deleted place, got {response.status}"
    
    print(f"Deletion verified: Place {place_id} returns 404 (Not Found) - successfully deleted")
    
    # Update global_gm.json with the verification status
    global_data["deletion_verified"] = True
    global_data["deleted_place_verification_status"] = "404 - Not Found"
    
    # Write updated data back to global_gm.json
    with open(global_data_path, "w") as file:
        json.dump(global_data, file, indent=4)
