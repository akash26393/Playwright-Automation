import time
from pages.LoginPage_sauce import LoginPage
from playwright.sync_api import Page, expect, Playwright
import utils.json_ops as json_ops

class APIUtils:

    def get_token(self, playwright: Playwright, user_cred):
        json_data = json_ops.read_json("data/creds.json")
        json_data = json_data["user_cred"]

        api_request = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        # request_payload = {"userEmail": user_cred["user_email"], "userPassword": user_cred["user_password"]}
        request_payload = {"userEmail": user_cred["user_email"], "userPassword": "Test_Test1"}
        response = api_request.post("api/ecom/auth/login",
                                  data=request_payload)
        response_json = response.json()
        print(f"Get Token: {response.json()}")
        return response_json["token"]

    def create_order(self, playwright: Playwright, user_cred):
        api_request = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        request_payload = {"orders": [{"country": "India", "productOrderedId": "6960eae1c941646b7a8b3ed3"}]}
        response = api_request.post("/api/ecom/order/create-order",
                                    data = request_payload,
                                    headers={"Authorization": self.get_token(playwright, user_cred),
                                             "Content-Type": "application/json"
                                             })
        print(f"Create Order: {response.json()}")
        response_json = response.json()
        return response_json["orders"][0]
