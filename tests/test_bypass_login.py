"""
Bypass Login when doing UI automation.
We will get login token using API call. and
store that token in local storage of browser.
"""
import json
import time

from playwright.sync_api import expect, Playwright
from utils.apiBase_old import APIUtils

def test_store_token(playwright: Playwright):
    # get token
    api_utils = APIUtils()
    token = api_utils.get_token(playwright)

    page = playwright.chromium.launch(headless=False).new_context().new_page()

    # Here we will add steps to add token in storage
    page.add_init_script(f"""
    localStorage.setItem("token", {json.dumps(token)})
    """)

    page.goto("https://rahulshettyacademy.com/client/")
    time.sleep(5)





