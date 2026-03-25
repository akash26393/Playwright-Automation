

from playwright.sync_api import Page, expect, Playwright

def test_playwright_add_cart(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with (page.expect_popup() as new_popup):
        page.locator(".blinkingText").filter(has_text="Free Access to").click()
        childWindow = new_popup.value
        expect(childWindow.locator(".page-title")).to_contain_text("Documents request")