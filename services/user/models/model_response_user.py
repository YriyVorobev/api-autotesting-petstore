from pydantic import BaseModel
from uuid import UUID
from typing import Optional


class UserResponse(BaseModel):

    code: int
    type: str
    message: int