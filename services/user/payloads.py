import allure
from faker import Faker

faker = Faker()


class Payload:
    @allure.title("create users")
    def create_user(self,user_id:int = faker.random_int(),user_status:int = faker.random_int()):
        return {
            "id": user_id,
            "username": faker.user_name(),
            "firstName": faker.first_name(),
            "lastName": faker.last_name(),
            "email": faker.email(),
            "password": faker.password(),
            "phone": faker.phone_number(),
            "userStatus": user_status
        }

    @allure.title("update_user")
    def update_user_name(self, user: dict):
        payload = user.copy()

        payload["firstName"] = faker.first_name()
        payload["email"] = faker.email()

        return payload

    @allure.title("with_list")
    def create_with_list_payload(self,user_id:int = faker.random_int(),user_status:int = faker.random_int()):
           return [ {
                "id": user_id,
               "username": faker.user_name(),
               "firstName": faker.first_name(),
               "lastName": faker.last_name(),
               "email": faker.email(),
               "password": faker.password(),
               "phone": faker.phone_number(),
                "userStatus": user_status
            },
           {
               "id": user_id,
               "username": faker.user_name(),
               "firstName": faker.first_name(),
               "lastName": faker.last_name(),
               "email": faker.email(),
               "password": faker.password(),
               "phone": faker.phone_number(),
               "userStatus": user_status
           }
           ]
