"""
Aim is to create an order using API call and
verify the order is placed using UI Automation
"""
import json
import time

from playwright.sync_api import expect, Playwright
from pages.DashboardPage import DashboardPage
from pages.LoginPage import LoginPage
from pages.OrderHistoryPage import OrderHistoryPage
from utils.apiBase import APIUtils
import pytest
import utils.json_ops as json_ops

json_data = json_ops.read_json("data/creds.json")
json_data = json_data["user_cred"]

@pytest.mark.parametrize("user_cred", json_data)
def test_api_response(playwright: Playwright, browserSetup, user_cred):

    # Create Order and capture OrderID
    api_utils = APIUtils()
    orderId = api_utils.create_order(playwright, user_cred)
    # print(f"OrderID1: {orderId}")

    # Login and check OrderID of last placed order
    login_page = LoginPage(browserSetup)
    # login_page.navigate("https://rahulshettyacademy.com/client/")
    login_page.login(user_cred["user_email"], user_cred["user_password"])

    if user_cred["scenario"] == "Valid":
        dashboard_page = DashboardPage(browserSetup)
        dashboard_page.click_orders_button()
        order_history_page = OrderHistoryPage(browserSetup)
        order_history_page.select_order(orderId)
        expect(browserSetup.locator(order_history_page.email_preheader)).to_have_text("Thank you for Shopping With Us")
    else:
        expect(browserSetup.locator(login_page.toast_container)).to_have_text("Incorrect email or password.")