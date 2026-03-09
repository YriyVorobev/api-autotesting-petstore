import allure
import requests
from services.user.payloads import Payload
from config.headers import Headers
from services.user.endpoints import Endpoints
from utills.helper import Helper
from services.user.models.model_response_user import UserResponse
from services.user.models.model_users import ModelUsers
from services.user.models.model_login import LoginResponse
from services.user.models.model_wtih_lst import CreateWithListResponse


class UserAPI(Helper):

    def __init__(self):
        self.payloads = Payload()
        self.headers = Headers()
        self.endpoints = Endpoints()

    @allure.step("Создание пользователя")
    def create_user(self, payload) -> UserResponse:
        response = requests.post(
            url= self.endpoints.CREATE_USER,
            headers= self.headers.basic,
            json= payload
        )

        return self.validate_response(response, UserResponse)

    @allure.step("Получить данные о пользователе по nick_name")
    def get_user(self, user_name: str) -> ModelUsers:
        response = requests.get(
            url= self.endpoints.GET_USER.format(username=user_name),
            headers=self.headers.basic,

        )

        return self.validate_response(response, ModelUsers)

    @allure.step("Обновление данных")
    def update_user(self, user_name: str, payload)-> UserResponse:
        response = requests.put(
            url=self.endpoints.UPDATE_USER.format(username=user_name),
            headers=self.headers.basic,
            json=payload
        )
        return self.validate_response(response, UserResponse)

    @allure.step("Вход в личный кабинет")
    def login_in(self, username:str, password: str)-> LoginResponse:
        response = requests.get(
            url=self.endpoints.LOGIN_USER,
            params={
                "username":username,
                "password":password
            },
            headers = self.headers.basic
        )
        return self.validate_response(response, LoginResponse)

    @allure.step("Создать списком")
    def create_with_list(self,payload)-> CreateWithListResponse:
        response = requests.post(
            url=self.endpoints.CREATE_WITH_LIST,
            headers=self.headers.basic,
            json=payload
        )
        return self.validate_response(response, CreateWithListResponse)
