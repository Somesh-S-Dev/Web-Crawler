from pydantic import BaseModel, HttpUrl
from typing import Optional

class Company(BaseModel):
    name: str
    website: str
    location: Optional[str] = None
