"""
Aim is to intercept response of View order api.
Let's say we have two orders in page.
User click on first order View button.
But It should mock response to View details of second order.
"""
import time

from playwright.sync_api import expect, Playwright
from utils.apiBase_old import APIUtils

fakePayloadResponse = {}
"""
Aim is to intercept response of Orders api.
Let's say we have several orders placed.
User click on orders button should get list of orders. but
We need to mock response of Orders api to response of empty order.
"""
def intercept_response(route):
    route.fulfill(json=fakePayloadResponse)  # We can also change url just like response(json)

def test_response_mock(playwright: Playwright):
    global fakePayloadResponse
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    fakePayloadResponse = {"data": [], "message": "No Orders"}

    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)

    # Login and check OrderID of last placed order
    page.goto("https://rahulshettyacademy.com/client/")

    page.locator("#userEmail").fill("patelakash@zoho.com")
    page.locator("#userPassword").fill("Test_Test1")
    page.get_by_role("button", name="Login").click()

    page.get_by_role("button", name="  ORDERS").click()
    print(page.locator(".mt-4").text_content())

"""
Aim is to intercept response of View order api.
Let's say we have two orders in page.
User click on first order View button.
But It should mock response to View details of second order.
"""

def test_swap_orders(playwright: Playwright):
    global fakePayloadResponse
    api_request = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
    api_utils = APIUtils()

    # Step 1: Get order IDs using API call
    response = api_request.get("/api/ecom/order/get-orders-for-customer/69ba396ff86ba51a65102b61",
                               headers={"Authorization": api_utils.get_token(playwright)})
    response_json = response.json()["data"]
    order_IDs = []
    for order in response_json:
        order_IDs.append(order["_id"])
    print(order_IDs)

    # Step 2: Get View button response of second order id in list.
    order_2_url = "/api/ecom/order/get-orders-details?id=" + order_IDs[1]

    response = api_request.get(order_2_url, headers={"Authorization": api_utils.get_token(playwright)})
    order_2_response = response.json()
    fakePayloadResponse = order_2_response

    # Step 3: Using UI Automation reach upto Orders page
    page = playwright.chromium.launch(headless=False).new_context().new_page()

    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", intercept_response)

    # Login and check Orders
    page.goto("https://rahulshettyacademy.com/client/")
    page.locator("#userEmail").fill("patelakash@zoho.com")
    page.locator("#userPassword").fill("Test_Test1")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="  ORDERS").click()

    # Step 4: Search for 0th order in list and click View
    order_row = page.locator("tr").filter(has_text=order_IDs[0])
    order_row.get_by_role("button", name="View").click()

    # Step 5: Verify that the details came for different order id
    print(f"Clicked on Order ID: {order_IDs[0]}")
    print(f"Got Details for Order ID: {page.locator(".col-text").text_content()}")

    time.sleep(5)






