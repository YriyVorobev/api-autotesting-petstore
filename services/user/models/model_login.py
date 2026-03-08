from pydantic import BaseModel

class LoginResponse(BaseModel):

    code: int
    type: str
    message: str

