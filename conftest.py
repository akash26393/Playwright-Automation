import pytest


def pytest_addoption(parser):
    """
    Add a command line option to specify the browser to run tests against.
    Supported browsers are chromium, firefox, and webkit.
    """
    parser.addoption("--browser_name", action="store", default="chromium",
                     help="Browser to run tests against: chromium, firefox, or webkit")
    
@pytest.fixture(scope="function")
def browserSetup(playwright, request):
    """
    Fixture that yields a playwright page object and tears down the browser and context
    after the test is finished.

    The browser to use is specified by the --browser_name command line option.
    Supported browsers are chromium, firefox, and webkit.
    """
    browser_name = request.config.getoption("--browser_name")
    if browser_name == "chromium":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)
    elif browser_name == "webkit":
        browser = playwright.webkit.launch(headless=False)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")
    
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/client/")
    
    yield page
    context.close()
    browser.close()