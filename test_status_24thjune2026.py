import pytest

def test_get_status(before_each_test):
    """Test GET /status endpoint returns 200 and correct status response"""
    response = before_each_test.get("/status")
    
    # Assert status code is 200
    assert response.status == 200, f"Expected status code 200, got {response.status}"
    
    # Assert JSON response
    response_data = response.json()
    assert response_data == {"status": "UP"}, f"Expected {{'status': 'UP'}}, got {response_data}"
