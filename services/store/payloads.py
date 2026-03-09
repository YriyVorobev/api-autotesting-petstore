import allure
from faker import Faker

faker =Faker()


class PayloadsStore:

    @allure.title("create order")
    def create_order(self,
        ids: int = faker.random_int(),
        pet_id: int = faker.random_int(),
        quantity: int =  faker.random_int(),
        status: str = "placed",
        complete: bool = True):

        return {
            "id": ids,
            "petId": pet_id,
            "quantity": quantity,
            "shipDate": faker.iso8601(),
            "status": status,
            "complete": complete
        }