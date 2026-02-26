from pydantic import BaseModel, Field, field_validator
from typing import Optional
import re

# Задания 1.4, 1.5*
class User(BaseModel):
    name: str
    id: Optional[int] = None
    age: Optional[int] = None

# Задания 2.1, 2.2*
class Feedback(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    message: str = Field(min_length=10, max_length=500)
    @field_validator('message')
    @classmethod
    def validate_message(cls, v: str) -> str:
        forbidden = r'(кринж|рофл|вайб)'
        if re.search(forbidden, v, re.IGNORECASE):
            raise ValueError("Использование недопустимых слов")
        return v
