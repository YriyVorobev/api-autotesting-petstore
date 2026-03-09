from services.user.api import UserAPI
from services.store.api import StoreAPI


class BaseTest:

    def setup_method(self):
        self.user_api = UserAPI()
        self.store_api = StoreAPI()
