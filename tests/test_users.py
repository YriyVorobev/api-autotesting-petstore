import allure
import pytest

from config.base_test import BaseTest

@allure.epic("users")
@allure.feature("create_user")
class TestUser(BaseTest):

    @allure.title("new_user")
    def test_users(self):
        payload = self.user_api.payloads.create_user()
        response = self.user_api.create_user(payload)

    @allure.title("get users")
    def test_get_users(self, created_user):
        self.user_api.get_user(created_user["username"])

    @allure.title("update user")
    def test_update_users(self,created_user):
        payload = self.user_api.payloads.update_user_name(
        created_user)
        response = self.user_api.update_user(created_user["username"],payload)

    @allure.title("Login in")
    def test_login(self, created_user):
        payload = self.user_api.login_in(
            created_user["username"],
            created_user["password"]
        )

    @allure.title("create with list")
    def test_user_list(self):
        payload = self.user_api.payloads.create_with_list_payload()
        response = self.user_api.create_with_list(payload)



