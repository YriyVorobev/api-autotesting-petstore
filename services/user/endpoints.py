from config.stages import get_stage

class Endpoints:

    STAGE = get_stage()

    CREATE_USER = f"{STAGE}/user"
    GET_USER = f"{STAGE}/user/{{username}}"
    UPDATE_USER = f"{STAGE}/user/{{username}}"
    LOGIN_USER = f"{STAGE}/user/login"
    CREATE_WITH_LIST = f"{STAGE}/user/createWithList"
