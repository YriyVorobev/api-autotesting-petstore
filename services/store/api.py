import allure
import requests
from services.store.payloads import PayloadsStore
from config.headers import Headers
from services.store.endpoints import EndpointsStore
from utills.helper import Helper
from services.store.models.model_order import ModelOrder
from config.headers import Headers



class StoreAPI(Helper):
    def __init__(self):
        self.payloads = PayloadsStore()

    @allure.title("Создание заказа")
    def create_order(self, payload) -> ModelOrder:
        response = requests.post(
            url= EndpointsStore.CREATE_ORDER,
            headers=Headers.basic,
            json=payload
        )

        return self.validate_response(response, ModelOrder)


