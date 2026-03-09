from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ModelOrder(BaseModel):

    id: int
    petId: int
    quantity: int
    shipDate: Optional[datetime]
    status: str
    complete: Optional[bool]