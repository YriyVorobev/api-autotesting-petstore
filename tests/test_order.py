import allure
from config.base_test import BaseTest

@allure.epic("Store")
@allure.feature("create order")
class TestOrder(BaseTest):

    @allure.title("создание ордера")
    def test_create_order(self):
        payload = self.store_api.payloads.create_order()
        response = self.store_api.create_order(payload)