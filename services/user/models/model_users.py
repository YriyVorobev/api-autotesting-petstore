from pydantic import BaseModel
from uuid import UUID
from typing import Optional

class ModelUsers(BaseModel):
    id: int
    username: str
    firstName: str
    lastName: str
    email: str
    password: str
    phone: str
    userStatus: int