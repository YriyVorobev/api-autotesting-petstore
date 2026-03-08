from services.user.api import UserAPI


class BaseTest:

    def setup_method(self):
        self.user_api = UserAPI()
