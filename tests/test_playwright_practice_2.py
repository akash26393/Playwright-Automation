import time
from os import name

from playwright.sync_api import Page, expect, Playwright

def test_handle_table(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")

    for idx in range(page.locator("th").count()):
        if page.locator("th").nth(idx).text_content() == "Price":
            columnIndex = idx
            break

    riceRow = page.locator("tr").filter(has_text="Rice")
    expect(riceRow.locator("td").nth(columnIndex)).to_have_text("37")

def test_dropdown(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")

    page.select_option("#dropdown-class-example", value="option1")
    time.sleep(5)
