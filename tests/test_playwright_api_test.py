"""
Aim is to create an order using API call and
verify the order is placed using UI Automation
"""
import time

from playwright.sync_api import expect, Playwright
from utils.apiBase import APIUtils

def test_api_response(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # Create Order and capture OrderID
    api_utils = APIUtils()
    orderId = api_utils.create_order(playwright)
    print(f"OrderID1: {orderId}")

    # Login and check OrderID of last placed order
    page.goto("https://rahulshettyacademy.com/client/")

    page.locator("#userEmail").fill("patelakash@zoho.com")
    page.locator("#userPassword").fill("Test_Test1")
    page.get_by_role("button", name="Login").click()

    page.get_by_role("button", name="  ORDERS").click()
    time.sleep(2)

    order_row = page.locator("tr").filter(has_text=orderId)
    # for cell in order_row.locator("td").all_inner_texts():
    #     print(cell)
    order_row.get_by_role("button", name="View").click()
    time.sleep(2)
    expect(page.locator(".email-preheader")).to_have_text("Thank you for Shopping With Us")
    # print(f"OrderID2: {page.locator("tr").filter(has_text=orderId)}")
    # expect(page.locator("th").filter(has_text=orderId)).to_have_count(1)


def test_orders_page(playwright: Playwright):
    api_resp = playwright.request.new_context(base_url="https://rahulshettyacademy.com/")
    api_utils = APIUtils()
    response = api_resp.get("api/ecom/order/get-orders-for-customer/69ba396ff86ba51a65102b61",
                            headers={"Authorization":api_utils.get_token(playwright)})
    response_json = response.json()["data"]
    # print(response_json)
    orderPrice = []
    for order in response_json:
        order_price = int(order["orderPrice"])
        orderPrice.append(order_price)
    max_price = max(orderPrice)
    print(f"max_price: {max_price}")



