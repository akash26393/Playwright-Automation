import time

from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    username = "#user-name"
    password = "#password"
    loginBtn = "#login-button"
    burgerBtn = "#react-burger-menu-btn"
    logoutBtn = "#logout_sidebar_link"
    cart_item = ".cart_item"
    checkout_btn = ".shopping_cart_link"
    item_list = ".inventory_item"

    def add_username(self, value):
        self.driver.find_element(*self.username).send_keys(value)

    def add_password(self, value):
        self.driver.find_element(*self.password).send_keys(value)

    def click_login(self):
        self.driver.find_element(*self.loginBtn).click()

    def click_logout(self):
        self.driver.find_element(*self.burgerBtn).click()
        time.sleep(1)
        self.driver.find_element(*self.logoutBtn).click()
        # self.driver.save_screenshot("screenshot.png")

    def is_login_ok(self):
        return "inventory" in self.driver.current_url

    def is_logout_ok(self):
        try:
            return self.driver.find_element(*self.loginBtn).is_displayed()
        except:
            return False

    def quit_browser(self):
        self.driver.quit()

