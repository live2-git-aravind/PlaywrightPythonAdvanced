
import json
from playwright.sync_api import  Playwright
import pytest
filepath ="C:\\PlaywrightAPITesting\\GoogleMap\\global_gm.json"
@pytest.fixture(scope="session")
def before_each_test(playwright: Playwright):
    with open(filepath,"r") as file:
        data = json.load(file)
    request= playwright.request.new_context(base_url = data['base_url'])
    yield request
    request.dispose()


