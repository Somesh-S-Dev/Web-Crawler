from pydantic import BaseModel

class Job(BaseModel):
    company: str
    website: str
    job_title: str
    location: str
    job_link: str
    match_score: int
