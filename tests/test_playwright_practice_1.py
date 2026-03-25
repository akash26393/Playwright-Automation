import time

from playwright.sync_api import Page, expect, Playwright, Dialog


def test_get_by_placeholder(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

"""
Handle Popop. Accept all upcoming popup.
"""
def test_handle_popup(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")

    page.on("dialog", lambda dialog:dialog.accept()) # This tells script that in case of any dialog popup in future, go and accept

    page.get_by_role("button", name="Confirm").click()
    time.sleep(2)
    page.get_by_role("button", name="Alert").click()
    time.sleep(2)

"""
Handle Popop using a function handler. Accept all upcoming popup.
"""
def popup_handle(dialog: Dialog):
    time.sleep(1)
    dialog.accept()

def test_handle_popup_2(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")

    page.on("dialog", popup_handle) # This tells script that in case of any dialog popup in future, go and accept

    page.get_by_role("button", name="Confirm").click()
    time.sleep(2)
    page.get_by_role("button", name="Alert").click()
    time.sleep(2)

def test_handle_frame(playwright: Playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")

    pageFrame = page.frame_locator("#courses-iframe")
    # pageFrame.locator(".new-navbar-highlighter").filter(has_text="All Access plan").click()
    pageFrame.get_by_role("link", name="All Access plan").click()
    expect(pageFrame.locator("body")).to_contain_text("Happy Subscibers!")
    time.sleep(5)

def test_mouse_hover(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("#mousehover").hover()
    time.sleep(2)
    page.get_by_role("link", name="Top").click()
    time.sleep(2)
