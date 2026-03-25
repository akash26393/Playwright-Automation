class OrderHistoryPage:
    def __init__(self, page):
        self.page = page

    order_row = "tr"
    view_btn = "View"
    email_preheader = ".email-preheader"

    def select_order(self, orderId):
        order_row = self.page.locator(self.order_row).filter(has_text=orderId)
        order_row.get_by_role("button", name=self.view_btn).click()