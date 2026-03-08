from pydantic import BaseModel
from uuid import UUID
from typing import Optional


class CreateWithListResponse(BaseModel):

    code: int
    type: str
    message: str