class LoginPage:
    def __init__(self, page):
        self.page = page

    username = "#userEmail"
    password = "#userPassword"
    loginBtn = "#login-button"
    burgerBtn = "#react-burger-menu-btn"
    logoutBtn = "#logout_sidebar_link"
    cart_item = ".cart_item"
    checkout_btn = ".shopping_cart_link"
    item_list = ".inventory_item"
    toast_container = "#toast-container"

    def navigate(self, url):
        self.page.goto(url)

    def login(self, username, password):
        self.page.locator(self.username).fill(username)
        self.page.locator(self.password).fill(password)
        self.page.get_by_role("button", name="Login").click()