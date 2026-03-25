import time

from playwright.sync_api import Page, expect, Playwright

def test_playwright_basics(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.google.com")

# Shortcut for using only for chromium engine and headless mode.
# Here page is fixture coming from Page class
# by default this will execute in headless mode. in terminal pass --headed to open browser
def test_playwright_page(page: Page):
    page.goto("https://www.google.com")

def test_playwright_login(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.saucedemo.com")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")

    #page.locator("#login-button").click()  # css selector by id
    page.locator(".submit-button").click()  # css selector by classname

    # Above is using get_by_id or css selector, but we can also use get_by_role method. it is stable method.
    # here used get locator by role as button. then if more than one buton in page we can
    # further filter by value(name of button). here name="login" (note it is not value="login").
    # page.get_by_role("button", name="login").click()

    time.sleep(5)

def test_playwright_login_fail(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.saucedemo.com")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauc") # Wrong Cred

    page.locator("#login-button").click()  # css selector by id
    # Here expect is assertion which has inbuilt wait until given element is visible.
    expect(page.get_by_text("Username and password do not match")).to_be_visible()

    time.sleep(3)