from pydantic import BaseModel
from typing import List, Optional

class CrawlRequest(BaseModel):
    skills: List[str]
    roles: List[str]
    locations: List[str]
    companies_source: str = "google_maps"
    max_companies: int = 100
