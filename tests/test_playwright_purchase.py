import time
from pages.LoginPage_sauce import LoginPage
from playwright.sync_api import Page, expect, Playwright

def test_playwright_add_cart(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.saucedemo.com")
    page.locator(LoginPage.username).fill("standard_user")
    page.locator(LoginPage.password).fill("secret_sauce")
    page.locator(LoginPage.loginBtn).click()

    item1 = page.locator(LoginPage.item_list).filter(has_text="Sauce Labs Backpack")
    item1.get_by_role("button", name="Add to cart").click()
    item2 = page.locator(LoginPage.item_list).filter(has_text="Sauce Labs Onesie")
    item2.get_by_role("button", name="Add to cart").click()

    page.locator(LoginPage.checkout_btn).click()
    expect(page.locator(LoginPage.cart_item)).to_have_count(2)