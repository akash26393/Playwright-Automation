from pytest_bdd import parsers, given, when, then, scenarios
from utils.apiBase import APIUtils
from playwright.sync_api import expect, Playwright
from pages.DashboardPage import DashboardPage
from pages.LoginPage import LoginPage
from pages.OrderHistoryPage import OrderHistoryPage
import pytest

scenarios('../feature/orderTransaction.feature')

@pytest.fixture
def shared_data():
    return {}

@given(parsers.parse('place the item order with "{username}" and "{password}"'))
def place_order(playwright: Playwright, username, password, shared_data):
    user_cred = {"user_email": username, "user_password": password}
    api_utils = APIUtils()
    print(f"User Cred: {user_cred}")
    orderId = api_utils.create_order(playwright, user_cred)
    shared_data["orderId"] = orderId

@given('the user is on landing page')
def landing_page(browserSetup, shared_data):
    login_page = LoginPage(browserSetup) # browserSetup will navigate to landing page hence not need to call navigate method here
    shared_data["login_page"] = login_page
    shared_data["browser_page"] = browserSetup

@when(parsers.parse('I login to portal with "{username}" and "{password}"'))
def login_portal(username, password, shared_data):
    login_page = shared_data["login_page"]
    login_page.login(username, password)

@when('navigate to orders page')
def navigate_to_orders_page(shared_data):
    dashboard_page = DashboardPage(shared_data["browser_page"])
    dashboard_page.click_orders_button()

@when('select the orderid')
def select_order(shared_data):
    order_history_page = OrderHistoryPage(shared_data["browser_page"])
    order_history_page.select_order(shared_data["orderId"])
    shared_data["order_history_page"] = order_history_page

@then('order message is successfully displayed')
def verify_order_placed(shared_data):
    expect(shared_data["browser_page"].locator(shared_data["order_history_page"].email_preheader)).to_have_text("Thank you for Shopping With Us")