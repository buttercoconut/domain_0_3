from pydantic import BaseModel
from typing import List

class Course(BaseModel):
    id: int
    title: str
    capacity: int
    enrolled: int = 0
